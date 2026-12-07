# Blog Petra AI

Blog statis untuk petrusmulyono.tech.

- `articles_*.py`, `pages.py`: isi artikel dan halaman
- `build.py`: membangun situs ke folder `public/` (`python3 build.py`)
- `pasang-blog.sh`: memasang/memperbarui blog di VPS (root)

Pasang pertama kali di VPS:

    cd /opt && git clone https://github.com/petrusmulyono3-spec/petra-blog.git && bash petra-blog/pasang-blog.sh

Perbarui:

    cd /opt/petra-blog && git pull && bash pasang-blog.sh
