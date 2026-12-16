-- Print one record per Safari tab: title, unit separator, URL, record separator.
-- These control characters cannot be confused with text in a page title.
if application "Safari" is not running then return ""

set unitSeparator to character id 31
set recordSeparator to character id 30
set output to ""

tell application "Safari"
	repeat with w in every window
		repeat with t in every tab of w
			set tabTitle to name of t
			set tabURL to URL of t
			-- Empty tabs and the Start Page have no URL.
			if tabTitle is missing value then set tabTitle to ""
			if tabURL is missing value then set tabURL to ""
			set output to output & tabTitle & unitSeparator & tabURL & recordSeparator
		end repeat
	end repeat
end tell

return output
