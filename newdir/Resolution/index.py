# Simple Propositional Logic Resolution - FIXED

# Facts and Rules
knowledge_base = [
    {'Smoke'},                    # There is smoke
    {'~Smoke', 'Fire'},           # Smoke → Fire = ~Smoke ∨ Fire
    {'~Fire', 'Alarm'},           # Fire → Alarm = ~Fire ∨ Alarm
]

def resolve(clause1, clause2):
    """Check if two clauses can be resolved"""
    for literal in clause1:
        if literal.startswith('~'):
            opposite = literal[1:]  # Remove ~
        else:
            opposite = '~' + literal
            
        if opposite in clause2:
            # Remove the complementary pair and combine
            new_clause = (clause1 - {literal}) | (clause2 - {opposite})
            return new_clause
    return None

def prove(goal):
    """Try to prove a goal using resolution"""
    # Negate the goal and add to knowledge base
    negated_goal = {'~' + goal} if not goal.startswith('~') else {goal[1:]}
    temp_kb = knowledge_base.copy()
    temp_kb.append(negated_goal)
    
    print(f"Trying to prove: {goal}")
    print("Knowledge Base:")
    for i, clause in enumerate(temp_kb):
        print(f"  {i+1}. {clause}")
    
    # Keep resolving until we find empty clause or no new clauses
    new_clauses = []
    all_clauses = temp_kb.copy()
    
    for i in range(len(all_clauses)):
        for j in range(i + 1, len(all_clauses)):
            new_clause = resolve(all_clauses[i], all_clauses[j])
            if new_clause and new_clause not in all_clauses and new_clause not in new_clauses:
                print(f"Resolved {all_clauses[i]} and {all_clauses[j]} -> {new_clause}")
                if len(new_clause) == 0:  # Empty clause means contradiction
                    print("✓ CONTRADICTION FOUND! Goal is proven.")
                    return True
                new_clauses.append(new_clause)
    
    if new_clauses:
        all_clauses.extend(new_clauses)
        # Try one more round with new clauses
        for i in range(len(all_clauses)):
            for j in range(i + 1, len(all_clauses)):
                new_clause = resolve(all_clauses[i], all_clauses[j])
                if new_clause and len(new_clause) == 0:
                    print(f"Resolved {all_clauses[i]} and {all_clauses[j]} -> {{}}")
                    print("✓ CONTRADICTION FOUND! Goal is proven.")
                    return True
    
    print("✗ Goal cannot be proven")
    return False

# Test the system
print("=== Smoke Alarm System ===")
print("Facts: There is smoke")
print("Rules: Smoke → Fire, Fire → Alarm")
print()

prove('Alarm')