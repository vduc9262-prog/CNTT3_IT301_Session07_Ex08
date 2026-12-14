# trinh_phat.py: trinh pha nhac bang danh sach lien ket doi, con tro current chi bai dang phat


class Node:
    def __init__(self, value):
        self.value = value
        self.prev = None
        self.next = None


class Player:
    def __init__(self):
        self.head = None       # bai dau danh sach phat
        self.tail = None       # bai cuoi danh sach phat
        self.current = None    # bai dang phat, None khi chua phat bai nao

    def add_last(self, code):
        # cho san, da dung: them bai vao cuoi, noi du hai chieu
        node = Node(code)
        if self.tail is None:
            self.head = node
            self.tail = node
        else:
            node.prev = self.tail
            self.tail.next = node
            self.tail = node

    def play_first(self):
        # bat dau phat tu bai dau danh sach
        if self.head is None:
            return 'Danh sách phát đang trống.'
        self.current = self.head
        return 'Đang phát: ' + self.current.value

    def next_song(self):
        # nut bai tiep theo: di theo next, kiem tra bien truoc khi doi current
        if self.current is None:
            return 'Chưa phát bài nào.'
        if self.current.next is None:
            return 'Đã ở bài cuối, không thể chuyển tiếp.'
        self.current = self.current.next
        return 'Đang phát: ' + self.current.value

    def prev_song(self):
        # nut bai truoc: di theo prev, khong di theo next; kiem tra bien truoc khi doi current
        if self.current is None:
            return 'Chưa phát bài nào.'
        if self.current.prev is None:
            return 'Đã ở bài đầu, không thể lùi.'
        self.current = self.current.prev
        return 'Đang phát: ' + self.current.value


if __name__ == '__main__':
    player = Player()
    for code in ['ZM001', 'ZM002', 'ZM003']:
        player.add_last(code)
    print(player.play_first())
    print(player.next_song())
    print(player.prev_song())
    print(player.prev_song())
    print(player.next_song())
    print(player.next_song())
    print(player.next_song())
    print(player.next_song())
    print('Bài đang phát:', player.current.value)

    # trinh pha moi mo, chua co bai va chua phat bai nao
    new_player = Player()
    print(new_player.next_song())
    print(new_player.play_first())
