on run argv
tell application "Google Chrome"
  repeat with w in windows
    repeat with t in tabs of w
      if URL of t starts with "https://chatgpt.com" then return execute t javascript (item 1 of argv)
    end repeat
  end repeat
end tell
end run
