def solution(id_list, report, k):
    report = set(report)
    
    reported = {uid: 0 for uid in id_list}
    
    for r in report:
        reporter, target = r.split()
        reported[target] += 1
    
    mail = {uid: 0 for uid in id_list}

    for r in report:
        reporter, target = r.split()

        if reported[target] >= k:
            mail[reporter] += 1
    
    return [mail[uid] for uid in id_list]