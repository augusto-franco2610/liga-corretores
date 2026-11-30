# Liga dos Corretores — Vale do Bosque

Ranking e pontos da Liga, abertos para qualquer pessoa (sem login).
Lançar pontos, ver o histórico e cadastrar a equipe: só com login Google da coordenação
(1imovjund@gmail.com, ou quem tiver papel "admin" ativo no Painel de Clientes).

Usa o mesmo projeto Firebase do Painel de Clientes (coleções liga_corretores, liga_lancs e liga_obs).
As regras completas estão em firestore.rules.

## Radar do plantão (pasta /radar)
App instalável no celular (augusto-franco2610.github.io/liga-corretores/radar/): cola-se o "Radar do plantão" do WhatsApp
e ele mostra visitas por imobiliária, fatia da Barreto e ranking dos corretores. Coleção radar_vb no mesmo Firebase;
leitura aberta, lançamento só para administradores.

## Clientes Vale do Bosque (pasta /clientes)
Painel da planilha "Clientes Vale do Bosque" (augusto-franco2610.github.io/liga-corretores/clientes/): funil, estágios,
quem cobrar, renda, equipe por gerente e corretor, e conferência da planilha. O administrador toca em "Atualizar da planilha"
(login Google com permissão de leitura da planilha) e o painel grava uma cópia no documento clientes_vb/planilha do Firebase.
Leitura só para administradores, gestores e visualizadores ativos — os dados dos clientes não ficam no GitHub.
