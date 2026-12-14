# Screenshots

Taken on 14 December 2026 from the running project.

- App pages and GitHub pages are real browser screenshots.
- Terminal images show the real output of each command, captured on this PC and
  drawn in a terminal-style window.
- The app ran in Docker Compose (`library-web` container) with sample books.

## Application (Task 1)
| File | Shows |
|------|-------|
| `01-app-empty-state.png` | Home page with no books (friendly empty state) |
| `02-app-add-error.png` | Error flash when title and author are empty |
| `03-app-book-added.png` | Success flash after adding a book |
| `04-app-book-issued.png` | Book issued to a borrower, summary cards updated |
| `05-app-home-with-books.png` | Full book list with Available / Issued badges |
| `06-app-search-results.png` | Case-insensitive search ("MARTIN") |
| `07-app-search-no-match.png` | Search with no results and the Clear link |
| `08-app-mobile.jpg` | Mobile layout (375 px wide) |

## Docker and Docker Compose (Tasks 3 and 4)
| File | Shows |
|------|-------|
| `10-docker-build.png` | `docker build` using cached layers |
| `11-docker-images.png` | The `library-app` image and its size |
| `12-docker-compose-ps.png` | `docker compose ps`: `library-web` running on port 5000 |
| `13-docker-ps.png` | `docker ps`: container ID, image and port mapping |
| `14-docker-compose-logs.png` | Container logs: running on 0.0.0.0:5000, debug mode off |
| `15-docker-volume.png` | Named volume `library_library-data` |
| `16-docker-persistence-down-up.png` | `docker compose down` then `up -d` |
| `17-app-after-down-up.png` | Same books still there after down/up (volume works) |

## Git and tests (Tasks 1 and 2)
| File | Shows |
|------|-------|
| `20-git-log-graph.png` | Commit graph with feature branches and `--no-ff` merges |
| `21-git-branches.png` | Local and remote branches |
| `22-pytest-17-passed.png` | `pytest -v`: 17 tests passed |

## GitHub and CI/CD (Tasks 2 and 5)
| File | Shows |
|------|-------|
| `30-github-repo-home.png` | Repository page with the CI passing badge |
| `31-github-branches.png` | All branches on GitHub |
| `32-github-commits.png` | Commit history of `main` |
| `40-actions-runs-list.png` | All CI runs: green, red (broken test), green again |
| `41-actions-green-run-steps.png` | A passing run with all 8 steps green |
| `42-actions-red-run-failed-test.png` | The failing run: "Run tests" red, later steps skipped |
| `43-pr-2-merged.png` | Pull request #2 merged after 2 checks passed |
