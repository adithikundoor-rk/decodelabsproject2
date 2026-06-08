# --- MODEL (Core State & Computations) ---
# Global running total tracking financial history (The Accumulator Pattern)
# Initialized OUTSIDE the loop to prevent memory "amnesia"
financial_ledger_total = 0.0

def process_transaction(input_string):
    """
    Validates data streams and transforms string feeds into floating points.
    Implements a structural 'Digital Poka-Yoke' safety mechanism.
    """
    global financial_ledger_total
    
    # Clean the raw input string
    clean_input = input_string.strip().lower()
    
    # Check for the Sentinel Kill Switch value
    if clean_input == 'quit':
        return "KILL_SWITCH"
        
    try:
        # Data Transformation Mechanism
        expense_amount = float(clean_input)
        
        if expense_amount < 0:
            return "[X] Error: Negative financial values are restricted."
            
        # Accumulating state validation path
        financial_ledger_total += expense_amount
        return f"[✓] Added: ${expense_amount:,.2f} | Running Balance: ${financial_ledger_total:,.2f}"
        
    except ValueError:
        # Defensive wall intercepting unstructured data stream crashes
        return "[X] Defensive Guard Triggered: Invalid input. Numerical input required."


# --- VIEW & CONTROLLER (Presentation Layer) ---
def boot_ledger_engine():
    """Manages the while True continuous audit chain loop."""
    print("\n" + "="*50)
    print("     DECODELABS COGNITIVE FINANCIAL ENGINE v2.0   ")
    print("="*50)
    print("Instructions: Enter numerical expenses sequentially.")
    print("Command Sentinel: Type 'quit' to halt processing.")
    print("="*50 + "\n")
    
    while True:
        # Raw material receiving input path
        raw_feed = input("Feed Transaction Data: ")
        
        # Route to processing engine
        execution_result = process_transaction(raw_feed)
        
        if execution_result == "KILL_SWITCH":
            # Directing the exit path route to output display safely
            break
        else:
            print(execution_result)
            
    # Final Presentation Output Display State
    print("\n" + "—"*50)
    print(f" FINAL AUDITED RUNNING TOTAL BALANCE : ${financial_ledger_total:,.2f}")
    print("—"*50)
    print("[✓] State tracking safely concluded. Engine offline.")

if __name__ == "__main__":
    boot_ledger_engine()