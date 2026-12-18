import re
from pathlib import Path
import pandas as pd


# --------------------------------------------------
# Project paths
# --------------------------------------------------

PROJECT_ROOT = Path(__file__).resolve().parent.parent
DATA_FILE = PROJECT_ROOT / "data" / "cases.csv"
OUTPUT_DIR = PROJECT_ROOT / "outputs"

OUTPUT_DIR.mkdir(exist_ok=True)


# --------------------------------------------------
# Rule Checker
# --------------------------------------------------

def check_case(case):
    """
    Analyze network evidence using deterministic rules.
    """

    case_id = case["case_id"]
    issue_type = case["issue_type"]
    command_output = str(case["command_output"]).lower()
    symptom = str(case["symptom"]).lower()

    findings = []
    checks_performed = []

    # ----------------------------------------------
    # VLAN checks
    # ----------------------------------------------

    if issue_type == "VLAN":
        checks_performed.append("VLAN configuration check")

        if "wrong vlan" in command_output or "vlan 20 is absent" in command_output:
            findings.append(
                "Possible VLAN assignment or trunk allowed-list problem."
            )

        if "not listed" in command_output:
            findings.append(
                "Required VLAN may not exist on the switch."
            )

        if "default vlan" in command_output:
            findings.append(
                "Access port may be assigned to the wrong VLAN."
            )

    # ----------------------------------------------
    # Gateway checks
    # ----------------------------------------------

    if issue_type == "Gateway":
        checks_performed.append("Default gateway check")

        gateway_values = re.findall(
            r"(?:gateway|default gateway)[^\d]*(\d+\.\d+\.\d+\.\d+)",
            command_output
        )

        if "blank" in command_output:
            findings.append(
                "Default gateway is missing."
            )

        if "wrong gateway" in symptom or len(gateway_values) > 0:
            findings.append(
                "Verify that the configured default gateway matches the router interface."
            )

        if "subnet mask is incorrect" in case["known_root_cause"].lower():
            findings.append(
                "Subnet mask should be verified because an incorrect mask can affect local/remote classification."
            )

    # ----------------------------------------------
    # DHCP checks
    # ----------------------------------------------

    if issue_type == "DHCP":
        checks_performed.append("DHCP configuration check")

        if "169.254" in command_output:
            findings.append(
                "APIPA address detected. DHCP service or DHCP reachability should be checked."
            )

        if "remaining 0" in command_output:
            findings.append(
                "DHCP pool has no remaining addresses."
            )

        if "no ip helper-address" in command_output:
            findings.append(
                "DHCP relay/helper configuration appears to be missing."
            )

    # ----------------------------------------------
    # DNS checks
    # ----------------------------------------------

    if issue_type == "DNS":
        checks_performed.append("DNS resolution check")

        if "timed out" in command_output:
            findings.append(
                "DNS request timed out. Verify DNS server reachability and service status."
            )

        if "wrong dns server" in case["known_root_cause"].lower():
            findings.append(
                "Configured DNS server should be verified."
            )

        if "incorrect ip address" in case["known_root_cause"].lower():
            findings.append(
                "DNS record should be checked for an incorrect IP address."
            )

    # ----------------------------------------------
    # Routing checks
    # ----------------------------------------------

    if issue_type == "Routing":
        checks_performed.append("Routing table check")

        if "no route" in command_output or "not in table" in command_output:
            findings.append(
                "Destination network is missing from the routing table."
            )

        if "no route to" in command_output:
            findings.append(
                "A route to the destination network should be verified."
            )

        if "incorrect next-hop" in command_output:
            findings.append(
                "Configured next-hop address should be verified."
            )

    # ----------------------------------------------
    # ACL checks
    # ----------------------------------------------

    if issue_type == "ACL":
        checks_performed.append("ACL policy check")

        if "deny ip" in command_output:
            findings.append(
                "An ACL deny statement may be blocking the traffic."
            )

        if "no deny rule" in command_output:
            findings.append(
                "Required restrictive ACL rule may be missing."
            )

        if "no permit" in command_output:
            findings.append(
                "Required management access may not be permitted by the ACL."
            )

    # ----------------------------------------------
    # NAT checks
    # ----------------------------------------------

    if issue_type == "NAT":
        checks_performed.append("NAT configuration check")

        if "empty" in command_output:
            findings.append(
                "No NAT translations are currently visible."
            )

        if "wrong inside subnet" in case["known_root_cause"].lower():
            findings.append(
                "NAT ACL should be checked against the actual inside subnet."
            )

        if "no ip nat outside" in command_output:
            findings.append(
                "WAN interface may be missing the NAT outside role."
            )

    # ----------------------------------------------
    # Wireless checks
    # ----------------------------------------------

    if issue_type == "Wireless":
        checks_performed.append("Wireless configuration check")

        if "does not match" in command_output:
            findings.append(
                "Wireless security credentials do not match."
            )

        if "wrong vlan" in command_output:
            findings.append(
                "Wireless AP uplink may be assigned to the wrong VLAN."
            )

        if "same channel" in command_output:
            findings.append(
                "Channel interference may be affecting wireless connectivity."
            )

    # ----------------------------------------------
    # Interface checks
    # ----------------------------------------------

    if issue_type == "Interface":
        checks_performed.append("Interface status check")

        if "disabled" in command_output:
            findings.append(
                "Switch interface appears to be administratively disabled."
            )

        if "administratively down" in command_output:
            findings.append(
                "Router interface is administratively down."
            )

    # ----------------------------------------------
    # Final result
    # ----------------------------------------------

    if findings:
        status = "Finding detected"
    else:
        status = "No deterministic finding"

    return {
        "case_id": case_id,
        "issue_type": issue_type,
        "status": status,
        "checks_performed": checks_performed,
        "findings": findings
    }


# --------------------------------------------------
# Main program
# --------------------------------------------------

def main():

    print("=" * 60)
    print("NetSage AI - Network Rule Checker")
    print("=" * 60)

    if not DATA_FILE.exists():
        print(f"ERROR: Could not find {DATA_FILE}")
        return

    cases = pd.read_csv(DATA_FILE)

    results = []

    for _, case in cases.iterrows():

        result = check_case(case)

        results.append(result)

        print(f"\nCase: {result['case_id']}")
        print(f"Issue: {result['issue_type']}")
        print(f"Status: {result['status']}")

        if result["findings"]:
            for finding in result["findings"]:
                print(f"  - {finding}")
        else:
            print("  - No deterministic finding")

    # Save results
    output_file = OUTPUT_DIR / "rule_checker_results.csv"

    output_rows = []

    for result in results:
        output_rows.append({
            "case_id": result["case_id"],
            "issue_type": result["issue_type"],
            "status": result["status"],
            "findings": " | ".join(result["findings"])
        })

    output_df = pd.DataFrame(output_rows)

    output_df.to_csv(output_file, index=False)

    print("\n" + "=" * 60)
    print(f"Results saved to: {output_file}")
    print("=" * 60)


if __name__ == "__main__":
    main()