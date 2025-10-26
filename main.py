import mido
outputs = mido.get_output_names()
print(outputs)

output_port = input("Select output device (list starts at 1): ")

out = mido.open_output(outputs[int(output_port)-1])

print(f"output port: {out}")

track_dict = {}
note_dict = {}
q = 1

while q:
#	track = input("Toggle track: ")
#	match track:
#		case 'q':
#			print("quitting")
#			q = 0
#		case _:
#			t = int(track)
#			if t in track_dict:
#				cc = track_dict[t]
#				if cc == 102:
#					track_dict[t] = 0
#				else:
#					track_dict[t] = 102
#			else:
#				track_dict[t] = 102
#			print(f"track: {t}, cc value: {track_dict[t]}")
#			cc_msg = mido.Message('control_change', channel=0, control=t, value=track_dict[t])
#			out.send(cc_msg)

    note_input = input("Toggle note: ")
    match note_input:
        case 'q':
            print("quitting")
            q = 0
        case _:
            note = int(note_input)
            if note in note_dict and note_dict[note]:
                out.send(mido.Message('note_off', note=note))
                note_dict[note] = False
                print(f"note {note}: OFF")
            else:
                out.send(mido.Message('note_on', note=note, velocity=64))
                note_dict[note] = True
                print(f"note {note}: ON")
