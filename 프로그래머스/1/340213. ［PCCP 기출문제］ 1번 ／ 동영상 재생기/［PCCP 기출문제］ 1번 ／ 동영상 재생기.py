from datetime import timedelta

def solution(video_len, pos, op_start, op_end, commands):
    video_len = timedelta(minutes=int(video_len.split(":")[0]), seconds=int(video_len.split(":")[1])).total_seconds()
    pos = timedelta(minutes=int(pos.split(":")[0]), seconds=int(pos.split(":")[1])).total_seconds()
    op_start = timedelta(minutes=int(op_start.split(":")[0]), seconds=int(op_start.split(":")[1])).total_seconds()
    op_end = timedelta(minutes=int(op_end.split(":")[0]), seconds=int(op_end.split(":")[1])).total_seconds()

    if pos <= op_end and pos >= op_start:
        pos = op_end

    command_dict = {"prev":-10, "next":10}

    for command in commands:
        pos += command_dict[command]

        if pos < 0 :
            pos = 0
        elif pos > video_len:
            pos = video_len

        if pos <= op_end and pos >= op_start:
            pos = op_end


    minutes, seconds = map(int, divmod(pos, 60))
    answer = f"{minutes:02}:{seconds:02}"
    return answer