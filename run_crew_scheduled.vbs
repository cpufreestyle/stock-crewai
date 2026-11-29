' stock-crewai scheduled run (hidden): invoked by Windows scheduled task
' 第三参必须为 True: 等子进程结束才能拿到真实返回码。
' 原来的 False 让 WScript 立刻退出, 计划任务永远记成功(Last Result: 0),
' 而 crew.py 实际失败 —— 2026-11-26/11-27 两次就是这样静默红的。
Set ws = CreateObject("WScript.Shell")
rc = ws.Run("""C:\Users\qm081\AppData\Local\Programs\Python\Python312\python.exe"" -u ""D:\aishare\repo\stock-crewai-master\run_crew_then_release.py""", 0, True)
WScript.Quit rc
