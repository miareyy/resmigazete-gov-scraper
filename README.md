# Resmi Gazete MCP Server

Resmi Gazete verilerini MCP üzerinden sunan bir sunucu. AI ajanları bu sunucuya bağlanarak gazete fihristlerini çekebilir, madde metinlerine erişebilir ve PDF indirebilir.

## Araçlar

| Tool | Ne yapar | Parametreler |
|------|----------|-------------|
| `gazete_cek` | Fihrist çeker | `hedef_tarih` |
| `icerik_cek` | Madde tam metnini çeker | `link` |
| `tarih_araligi_cek` | Birden fazla tarih çeker | `baslangic`, `bitis` |
| `pdf_indir` | PDF indirir | `hedef_tarih` |
| `kayitli_gazete_oku` | Cache'den okur | `hedef_tarih` |

## Proje Yapısı

```
resmigazete-mcp/
├── sunucu/
│   ├── sunucu.py       # MCP server
│   └── modeller.py     # Pydantic şemaları
├── scraper/
│   ├── ag.py           # HTTP istemcisi
│   ├── ayristirici.py  # HTML parser
│   └── icerik.py       # İçerik çekici
├── kayit/
│   ├── dosya.py        # JSON kayıt
│   └── pdf.py          # PDF kayıt
├── araclar/
│   ├── log.py          # Loglama
│   └── tarih.py        # Tarih yardımcıları
├── config.py           # Ayarlar
├── client.py           # Test istemcisi
└── main.py             # CLI
```

## Kurulum

```bash
git clone https://github.com/KULLANICI/resmigazete-mcp.git
cd resmigazete-mcp
pip install -r requirements.txt
```

## Kullanım

### MCP Server

```bash
python sunucu/sunucu.py
```

### MCP Inspector

```bash
npx -y @modelcontextprotocol/inspector python sunucu/sunucu.py
```

### Gemini CLI

`~/.gemini/settings.json`:

```json
{
  "mcpServers": {
    "resmigazete": {
      "command": "python",
      "args": ["sunucu/sunucu.py"],
      "cwd": "/path/to/resmigazete-mcp"
    }
  }
}
```

### Claude Desktop

`claude_desktop_config.json`:

```json
{
  "mcpServers": {
    "resmigazete": {
      "command": "python",
      "args": ["sunucu/sunucu.py"],
      "cwd": "/path/to/resmigazete-mcp"
    }
  }
}
```

### CLI

```bash
python main.py                         # Menü
python main.py 01.05.2024              # Tek tarih
python main.py 01.01.2024-31.01.2024   # Tarih aralığı
```

### Test

```bash
python client.py
```

## Notlar

- Encoding otomatik tespit edilir (windows-1254)
- Başarısız istekler otomatik yeniden denenir
- Veriler `veri/` klasörüne cache'lenir
- Mükerrer gazeteler otomatik tespit edilir

## Teknolojiler

FastMCP, Pydantic, BeautifulSoup4, requests

## Lisans

MIT
