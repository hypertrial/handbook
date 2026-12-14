import Std

inductive Op where
  | put (value : String)
  | take
  deriving Repr

structure QueueState where
  accepted : List String := []
  removed : List String := []
  pending : List String := []
  deriving Repr

def step (capacity : Nat) (op : Op) (state : QueueState) : QueueState × String :=
  match op with
  | .put value =>
    if state.pending.length < capacity then
      ({ state with accepted := state.accepted ++ [value],
                    pending := state.pending ++ [value] }, "true")
    else (state, "false")
  | .take =>
    match state.pending with
    | [] => (state, "none")
    | head :: tail =>
      ({ state with removed := state.removed ++ [head], pending := tail }, head)

def run (capacity : Nat) : List Op → QueueState → QueueState
  | [], state => state
  | op :: ops, state => run capacity ops (step capacity op state).1

def FIFO (state : QueueState) : Prop :=
  state.removed ++ state.pending = state.accepted

theorem step_preserves_fifo (capacity : Nat) (op : Op) (state : QueueState)
    (h : FIFO state) : FIFO (step capacity op state).1 := by
  cases op with
  | put value =>
    simp only [step]
    split
    · change state.removed ++ (state.pending ++ [value]) = state.accepted ++ [value]
      exact Eq.trans (List.append_assoc ..).symm (congrArg (· ++ [value]) h)
    · exact h
  | take =>
    simp only [step]
    cases hp : state.pending with
    | nil => exact h
    | cons head tail =>
      simp only [FIFO] at h ⊢
      simp only [hp] at h
      simpa only [List.append_assoc, List.singleton_append] using h

theorem fifo_all_traces (capacity : Nat) (ops : List Op) :
    FIFO (run capacity ops {}) := by
  have preserve : ∀ (ops : List Op) (state : QueueState), FIFO state → FIFO (run capacity ops state) := by
    intro ops
    induction ops with
    | nil => intro state h; exact h
    | cons op ops ih =>
      intro state h
      exact ih _ (step_preserves_fifo capacity op state h)
  exact preserve ops {} rfl

#print axioms fifo_all_traces
