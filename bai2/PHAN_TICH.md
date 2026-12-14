# phan tich loi: nut bai truoc va nut bai tiep theo

## 1. current o dau sau play_first() va next_song(); prev_song() hien tai doi theo lien ket nao, toi node nao

- sau play_first(): current duoc gan bang self.head, nen current la node dau tien, mang gia tri ZM001.
- sau next_song(): current di theo lien ket next mot buoc, nen current la node thu hai, ZM002.
- prev_song() hien tai viet la self.current = self.current.next, nen di theo lien ket next (sai chieu: di tien chu khong lui). tu ZM002 no nhay sang ZM003 thay vi lui ve ZM001. vi vay dong thu ba ket qua in ra 'Đang phát: ZM003' la sai.

## 2. dong lenh can sua trong prev_song de lui dung chieu

- dong sai la self.current = self.current.next.
- sua thanh self.current = self.current.prev de lui theo dung lien ket lui cua danh sach lien ket doi.

## 3. lan bam bai truoc thu hai cua ma hien tai: current thanh gi; vi sao co AttributeError: 'NoneType' object has no attribute 'value'

- lan bam dau tien: tu ZM002, loi next dua current thanh ZM003.
- lan bam thu hai: ZM003 la node cuoi nen ZM003.next la None. lenh gan self.current = self.current.next lam current = None.
- dong return thuc hien 'Đang phát: ' + self.current.value; bay gio self.current la None nen khong co thuoc tinh value, nen bao AttributeError: 'NoneType' object has no attribute 'value'. loi xay ra o dong return, sau khi current da bi gan thanh None.

## 4. sau loi trinh pha con biet bai dang phat la bai nao khong; vi sao phai kiem tra bien truoc khi doi current, khong phai sau

- sau loi current la None: trinh pha mat dau bai dang phat, khong con biet dang o ZM003 nua, du head va tail van con. day la ly do ung dung dung h lai phai dong mo lai.
- neu kiem tra sau khi doi: current da bi gan None roi, node cuoi khong con duoc tham chieu boi current nen khong khoi phuc lai duoc; moi lan bam nut sau do se bao loi lai.
- phai kiem tra bien truoc: neu o bien (next hoac prev la None) thi giu nguyen current va tra ve thong bao, khong gan gi ca; chi khi con buoc di moi doi current. kiem tra sau la da qua muon, mat trang thai.

## 5. dieu kien nhan dang dang o bai cuoi va dang o bai dau, chi dung current, khong dung head, tail

- dang o bai cuoi: self.current.next is None.
- dang o bai dau: self.current.prev is None.
- hai nut di chuyen chi can thong tin tu chinh node dang phat hien thoi.

## 6. trinh pha moi mo: current la gi; next_song() cua ma hien tai bao loi gi, o dong nao

- trinh pha moi mo: head, tail, current deu la None; current la None vi chua phat bai nao.
- next_song() hien tai chay dong self.current = self.current.next; vi self.current la None nen truy cap .next bao AttributeError: 'NoneType' object has no attribute 'next'. loi o dong gan, truoc khi toi dong return.
- sua: neu self.current is None thi tra ve 'Chưa phát bài nào.' va giu nguyen current. prev_song() xu ly giong het.

## 7. play_first() cua ma hien tai lam gi khi danh sach chua co bai; can sua the nao

- hien tai: self.current = self.head (bang None khi danh sach rong), roi tra ve 'Đang phát: ' + self.current.value; truy cap value cua None nen bao AttributeError: 'NoneType' object has no attribute 'value'.
- sua: kiem tra self.head is None truoc; neu rong thi tra ve 'Danh sách phát đang trống.' va de current la None; neu co bai thi gan current = self.head roi tra ve 'Đang phát: ' + self.head.value.

## 8. moi lan bam nut ton bao nhieu buoc; neu danh sach phat la danh sach lien ket don thi nut bai truoc ton bao nhieu buoc, vi sao

- danh sach lien ket doi: moi lan bam next hoac prev chi di dung mot lien ket (next hoac prev), nen ton 1 buoc, khong phu thuoc so bai; danh sach 3 bai hay 3.000 bai deu 1 buoc, do la thoi gian O(1).
- neu la danh sach lien ket don (chi co next, khong co prev): nut bai truoc khong co lien ket lui, phai duyet tu head theo next den node dung truoc current. di tu dau danh sach den gan cuoi mat gan n buoc; trung binh n / 2 buoc, do la O(n). moi lan bam prev phai duyet lai tu dau, rat cham voi danh sach dai.

## bang trang thai

| thao tac | current truoc | current sau | thong bao tra ve |
|---|---|---|---|
| play_first() | None | ZM001 | Đang phát: ZM001 |
| next_song() | ZM001 | ZM002 | Đang phát: ZM002 |
| prev_song() | ZM002 | ZM001 | Đang phát: ZM001 |
| prev_song() | ZM001 | ZM001 (giu nguyen) | Đã ở bài đầu, không thể lùi. |
| next_song() o ZM003 | ZM003 | ZM003 (giu nguyen) | Đã ở bài cuối, không thể chuyển tiếp. |
