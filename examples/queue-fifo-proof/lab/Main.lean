import Queue

-- Enumerate the same ordered operations and trace lengths as test_work_queue.py.
def operations : List Op := [.put "A", .put "B", .take]

def sequences : Nat → List (List Op)
  | 0 => [[]]
  | n + 1 => operations.flatMap fun op => (sequences n).map (op :: ·)

def showTrace (ops : List Op) : String := Id.run do
  let mut state : QueueState := {}
  let mut pieces : List String := ["start"]
  for op in ops do
    let (next, result) := step 2 op state
    state := next
    pieces := pieces ++ [result ++ ":" ++ String.intercalate "" state.pending]
  return String.intercalate "|" pieces

def main : IO Unit := do
  for n in [0:5] do
    for trace in sequences n do
      IO.println (showTrace trace)
