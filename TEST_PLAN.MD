# Solar System Assessment SHU Cyber Security Class Test Plan

## 1. Data Loading Tests
| Test Case | Input | Expected Result |
|-----------|-------|----------------|
| Load JSON file | planets.json | All 8 planets loaded |
| Missing file | invalid.json | Program error handled |

## 2. Planet Search
| Test Case | Input | Expected Result |
|-----------|-------|----------------|
| Valid planet | Earth | Planet object returned |
| Invalid planet | Pluto | None returned |
| Case insensitive | earth | Earth returned |

## 3. Moon Count
| Test Case | Input | Expected Result |
|-----------|-------|----------------|
| Earth | 1 |
| Mercury | 0 |

## 4. Mass Retrieval
| Test Case | Input | Expected Result |
|-----------|-------|----------------|
| Neptune | 1.02e26 |

## 5. Input Validation
| Test Case | Input | Expected Result |
|-----------|-------|----------------|
| Blank input | "" | Prompt again |
| Invalid menu | 9 | Error message |

## 6. Integration Testing
- User can navigate menu without the program crashing.
- Program exits correctly.
- Invalid entries handled gracefully.
