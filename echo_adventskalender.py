# =====================================================================

#https://www.google.com/search?q=Onderaan+staan+een+aantal+eisen+die+zorgen+dat+de+buurtbatterij+vaak+doet+klappen.+Kan+je+zien+of+ik+deze+al+ingebouwd+heb.+Eerlijk&sca_esv=33687103bffd3b24&sxsrf=AKL5yDiCuja7_E7G6I3m7VENJ7Re2NlKoA%3A1795949621077&source=hp&ei=NQQMa8b_AcOXi-gP-tiEyQU&iflsig=AHSINFcAAAAAawwSRdP6BNP5xYlcrdmURZDsHhheLEo9&aep=107&ved=2ahUKEwiG7sjZga2YAxXDywIHHXosIVkQteYPegQIABAj&cs=0&oq=Onderaan+staan+een+aantal+eisen+die+zorgen+dat+de+buurtbatterij+vaak+doet+klappen.+Kan+je+zien+of+ik+deze+al+ingebouwd+heb.+Eerlijk&gs_lp=EhBnd3Mtd2l6LW1vZGVsZXNzIoMBT25kZXJhYW4gc3RhYW4gZWVuIGFhbnRhbCBlaXNlbiBkaWUgem9yZ2VuIGRhdCBkZSBidXVydGJhdHRlcmlqIHZhYWsgZG9ldCBrbGFwcGVuLiBLYW4gamUgemllbiBvZiBpayBkZXplIGFsIGluZ2Vib3V3ZCBoZWIuIEVlcmxpamtIv8YIUL7NBFj0jAhwAXhwkAEAmAFGoAHtAaoBATa4AQHIAQD4AQGYAgSgAsUBqAIAwgIQECMY8AUYngYYogcY6gIYJ8ICEBAjGKIHGJ4GGPAFGOoCGCfCAgcQIxjqAhgnmAMJ8QXXlwX4cU5ViJIHATSgB8DlAbIHATO4B7wBwgcFMC4yLjLIBw2ACAE&sclient=gws-wiz-modeless&gsessionid=j5wDk9jDJCRUF2frjkOTIZy-hSOAZvXPxWpFMk_MJC1W7hzxTgGe_A&lns_mode=cvst&lsessionid=1Bn-U62kREVcfDTHbnoQkihVVYjDcgMHWQfXyPX01cVbl7TXdscsEw&vit=multi&atvm=2&mstk=AUtExfADwWUepyYaQMa-qLYjlbQGT4zr5pjr0EQEjXwvoB4VLLB28FbqIyqj1cxT9r55vtoDxJsAKogvSsxmfbvtEa6_h2667YY6h6hLY8c-3LGEm59sQJmYWYtT2VsMDoEUK-w3Ww-cl3Lt8o2Vz6kHAe4TZs1m_1AMDmZlmaES4mnWSIRqjJDwQwX91eG5cC-ENxcg-lbVY-qNJHcNiHrr8M4VCbdkBKMUnaPBSuvxcKbD1zGr3UJPegK4FsIXGaTcuJ7xzwYo4zmNsg&csuir=1&mtid=wwQMa_-vMvKD9u8P7ZWdkQM&elids=CLmgoq6tvbedqwEQARgBIhA0ACRIhKV72bYiXZGaQOJtMoIBIgJyYSgOQnQKLmxmZS1kdW1teTo0NTg5MWE0YS1jMTMwLTQ4NTEtOGIzMC1hNDgzZjZhZTRjNWESQgpAL2Jucy9yYS9ib3JnL3JhL2Jucy9sZW5zLWZyb250ZW5kLWFwaS9wcm9kLmxlbnMtZnJvbnRlbmQtYXBpLzEzNloECgJyYTiQiMCD0a2YA1AAaglpbWFnZS9wbmc%2CCMix99HVuvaXuwEQARgBIhBLQHFeJSXP2_Itj6xvaHm3MoIBIgJyYSgPQnQKLmxmZS1kdW1teTo5ZTA1MDc0YS01NTYwLTRlMTQtYjgxOC1kNmE3YjU3ZDk1MTUSQgpAL2Jucy9yYS9ib3JnL3JhL2Jucy9sZW5zLWZyb250ZW5kLWFwaS9wcm9kLmxlbnMtZnJvbnRlbmQtYXBpLzM1MVoECgJyYTjIysu01a2YA1AAaglpbWFnZS9wbmc&udm=50



# HULPMODULE: EC-HOe10 ADVENTSKALENDER (6 SPECIALISTISCHE LUIKJES)
# Sla dit bestand op als 'echo_adventskalender.py' in dezelfde map
# als 'EC-HO_Pool_Simulator_v7.0.py'.
# =====================================================================
import math
import numpy as np
import pandas as pd
import matplotlib.pyplot as plt
import streamlit as st


def _teken_homewizard_cirkel(ax, titel, waarde, max_waarde, eenheid, subtekst, kleur_ring):
    """Tekent een ronde HomeWizard-stijl LED-ring met grote waarde in het midden."""
    pct = min(1.0, max(0.0, waarde / max(1e-6, max_waarde)))
    hoek = pct * 360.0

    # Achtergrondring (lichtgrijs) en gekleurde voortgangsring
    ax.pie([1], radius=1.0, colors=["#e2e8f0"], wedgeprops=dict(width=0.22, edgecolor="white"))
    if pct > 0:
        ax.pie(
            [hoek, 360.0 - hoek],
            radius=1.0,
            startangle=90,
            counterclock=False,
            colors=[kleur_ring, "none"],
            wedgeprops=dict(width=0.22, edgecolor="none")
        )

    ax.text(0, 0.08, f"{waarde:,.1f}{eenheid}".replace(",", "X").replace(".", ",").replace("X", "."),
            ha="center", va="center", fontsize=15, fontweight="bold", color="#0f172a")
    ax.text(0, -0.22, subtekst, ha="center", va="center", fontsize=8.5, fontweight="bold", color="#475569")
    ax.set_title(titel, fontsize=10, fontweight="bold", pad=6)
    ax.set(aspect="equal")


def toon_adventskalender(ctx):
    """Rendert de 6 uitklapbare Adventskalender-luikjes voor de Nerd-modus."""
    st.markdown("---")
    st.header("🎄 EC-HOe10 Adventskalender (Diepgaande Analyses per Onderwerp)")
    st.caption("Klik een luikje open om specialistische doorrekeningen te bekijken. Gesloten luikjes vertragen het dashboard niet.")

    res = ctx["res"]
    t_cfg = ctx["t_cfg"]
    v_db = ctx["v_db"]
    defaults = ctx["defaults"]
    aannames = ctx["aannames"]
    adv = aannames.get("adventskalender", {})
    gym_cfg = aannames.get("gymzaal", {})

    pool_alfa = ctx["pool_alfa"]
    pool_beta = ctx["pool_beta"]
    totale_woningen = ctx["totale_woningen"]
    totale_kwp = ctx["totale_kwp"]
    ui_bat_cap = ctx["ui_bat_cap"]
    ui_bat_crate = ctx["ui_bat_crate"]
    vaste_lasten = ctx["vaste_lasten"]
    m_verbruik = ctx["m_verbruik"]
    m_opwek = ctx["m_opwek"]
    b_totaal = ctx["b_totaal"]
    kosten_smaak1_vast = ctx["kosten_smaak1_vast"]
    nota_title = ctx["nota_title"]

    # =================================================================
    # LUIKJE 1: FINANCIËN, P10/P50/P90 WEER, AFLOSSING & LIQUIDITEIT
    # =================================================================
    with st.expander("🚪 Luikje 1 — Financiën & Bank (P10/P50/P90 Weer, Aflossing DSCR & Maandkasstroom)", expanded=False):
        st.subheader("1A. Weer-Stresstest (P90 Somber Jaar vs. P50 Normaal vs. P10 Topjaar)")
        inv_netto = res["inv_bat"]
        jaar_afschr = inv_netto / defaults["accu_afschrijving_jaar"]
        weer_marge = adv.get("weer_stresstest_marge", 0.15)

        weer_rijen = []
        extra_accu_lasten = (
            res.get("extra_gv_vastrecht", 0.0)
            + res.get("verzekering_accu_jaar", 0.0)
            + res.get("meetkosten_combi_jaar", 0.0)
            + res.get("eb_kosten_opslag", 0.0)
        )
        weerscenarios = [
            (f"P90: Somber weerjaar (-{weer_marge*100:.0f}% zon)", 1.0 - weer_marge),
            ("P50: Normaal weerjaar (Basis)", 1.00),
            (f"P10: Zonnig topjaar (+{weer_marge*100:.0f}% zon)", 1.0 + weer_marge)
        ]
        for label, factor in weerscenarios:
            bruto_w = res["kas_winst"] * factor
            netto_na_lasten = bruto_w - vaste_lasten - extra_accu_lasten - res.get("obligatie_rente_euro", 0.0)
            tvt_w = (inv_netto / netto_na_lasten) if (inv_netto > 0 and netto_na_lasten > 0) else 0.0
            weer_rijen.append({
                "Weerscenario": label,
                "Bruto Clubkas (€/j)": f"€ {bruto_w:,.2f}".replace(",", "X").replace(".", ",").replace("X", "."),
                "Netto Kasstroom (€/j)": f"€ {netto_na_lasten:+,.2f}".replace(",", "X").replace(".", ",").replace("X", "."),
                "Terugverdientijd Accu": f"{tvt_w:.1f} jaar" if 0 < tvt_w <= 25 else ("> 25 jaar" if inv_netto > 0 else "N.v.t. (0 kWh)")
            })
        st.dataframe(pd.DataFrame(weer_rijen), width="stretch", hide_index=True)

        st.subheader("1B. Financiering, Aflossingstabel (DSCR) & Restwaarde Jaar 15")
        fin_c1, fin_c2, fin_c3 = st.columns(3)
        with fin_c1:
            rente_lening = st.slider("Rente lening / obligaties (%):", 1.0, 7.0, t_cfg["obligatie_rente_pct"] * 100.0, step=0.5, key="adv_rente") / 100.0
        with fin_c2:
            looptijd_lening = st.slider("Looptijd aflossing (jaar):", 5, 15, 12, step=1, key="adv_looptijd")
        with fin_c3:
            restwaarde_pct = st.slider("Restwaarde batterij Jaar 15 (%):", -10, 30, 10, step=5, key="adv_rest") / 100.0

        netto_vrije_kas = res["kas_winst"] - vaste_lasten - extra_accu_lasten
        if inv_netto > 0:
            annuiteit = inv_netto * (rente_lening / (1 - (1 + rente_lening) ** (-looptijd_lening)))
            dscr = netto_vrije_kas / max(1.0, annuiteit)
            restwaarde_euro = inv_netto * restwaarde_pct
            dscr_norm = adv.get("bank_dscr_norm", 1.20)
            st.info(
                f"🏦 **Bank-check (DSCR):** Jaarlijkse rente + aflossing = **€ {annuiteit:,.0f}/j** | "
                f"Vrije kasstroom = **€ {netto_vrije_kas:,.0f}/j** → **DSCR = {dscr:.2f}** "
                f"({'✅ Voldoet aan banknorm ≥ ' + f'{dscr_norm:.2f}'.replace('.', ',') if dscr >= dscr_norm else '⚠️ Onder banknorm ' + f'{dscr_norm:.2f}'.replace('.', ',') + ' — meer subsidie of eigen inleg nodig'}) | "
                f"Restwaarde/sanering Jaar 15: **€ {restwaarde_euro:+,.0f}**.".replace(",", ".")
            )
        else:
            st.success("✅ Geen lening nodig in Fase 1 (€ 0 investering).")

        st.subheader("1C. Maand-voor-Maand Liquiditeitsbegroting (Werkkapitaal-check)")
        maanden = ["Jan", "Feb", "Mrt", "Apr", "Mei", "Jun", "Jul", "Aug", "Sep", "Okt", "Nov", "Dec"]
        v_maand = np.array_split(np.sum(m_verbruik, axis=1), 12)
        o_maand = np.array_split(np.sum(m_opwek, axis=1), 12)
        p2p_maand = [float(np.sum(np.minimum(v_maand[m], o_maand[m]))) for m in range(12)]
        som_p2p_m = max(1.0, sum(p2p_maand))

        kas_per_mnd = [(res["kas_winst"] * (p / som_p2p_m)) - ((vaste_lasten + extra_accu_lasten) / 12.0) for p in p2p_maand]
        cum_mnd = np.cumsum(kas_per_mnd)
        min_buffer_nodig = abs(min(0.0, float(np.min(cum_mnd))))

        fig_liq, ax_liq = plt.subplots(figsize=(8.5, 3.0))
        ax_liq.bar(maanden, kas_per_mnd, color=["#16a34a" if x >= 0 else "#dc2626" for x in kas_per_mnd], alpha=0.8)
        ax_liq.plot(maanden, cum_mnd, color="#1d4ed8", marker="o", linewidth=2, label="Cumulatief banksaldo (€)")
        ax_liq.axhline(0, color="black", linewidth=0.8)
        ax_liq.set_ylabel("Euro (€)", fontweight="bold", fontsize=8)
        ax_liq.set_title(f"Maandelijkse Kasstroom (Min. startbuffer op bankrekening: € {min_buffer_nodig:,.0f})".replace(",", "."), fontweight="bold", fontsize=9)
        ax_liq.grid(True, axis="y", linestyle=":")
        ax_liq.legend(fontsize=8)
        st.pyplot(fig_liq)

    # =================================================================
    # LUIKJE 2: FISCAAL (COÖPERATIE VS. BV), VvE DAKHUUR & ROUTEKAART
    # =================================================================
    with st.expander("🚪 Luikje 2 — Fiscaal (BTW/Vpb), VvE-Dakhuur, Ledenverloop & Mijlpalen", expanded=False):
        st.subheader("2A. Fiscale Keuze: Batterij in Coöperatie vs. Project-BV")
        if inv_netto > 0:
            btw_fractie = (t_cfg["btw_factor"] - 1.0) / t_cfg["btw_factor"]
            btw_voordeel_bv = inv_netto * btw_fractie
            netto_winst_jaar = max(0.0, res["kas_winst"] - vaste_lasten - extra_accu_lasten - jaar_afschr)
            vpb_tarief = adv.get("vpb_tarief_laag", 0.19)
            vpb_jaar = netto_winst_jaar * vpb_tarief
            df_fisc = pd.DataFrame({
                "Rechtsvorm": ["1. Rechtstreeks in Coöperatie", "2. Aparte Project-BV (100% dochter)"],
                f"{(t_cfg['btw_factor']-1)*100:.0f}% BTW-teruggave op aankoop": ["€ 0 (Vrijgesteld / geen aftrek)", f"+ € {btw_voordeel_bv:,.0f} direct terug".replace(",", ".")],
                f"Vennootschapsbelasting ({vpb_tarief*100:.0f}% Vpb)": ["Vaak vrijgesteld bij enkel ledenlevering", f"- € {vpb_jaar:,.0f}/jaar over winst".replace(",", ".")],
                "Netto investering na BTW": [f"€ {inv_netto:,.0f}".replace(",", "."), f"€ {inv_netto - btw_voordeel_bv:,.0f}".replace(",", ".")]
            })
            st.dataframe(df_fisc, width="stretch", hide_index=True)
        else:
            st.info("In Fase 1 (€ 0 hardware-investering) is een aparte Project-BV niet nodig.")

        st.subheader("2B. VvE- & Woningcorporatie Dakhuur-Calculator")
        dakhuur_ct = st.slider("Gewenste dakhuur aan VvE / Corporatie (€/kWh):", 0.000, 0.030, 0.010, step=0.002, format="%.3f", key="adv_dakhuur")
        marge_over = t_cfg["cooperatie_marge_accu"] - dakhuur_ct
        st.write(
            f"Bij een coöperatiemarge van **€ {t_cfg['cooperatie_marge_accu']:.3f}/kWh** en een dakhuur van **€ {dakhuur_ct:.3f}/kWh** "
            f"houdt de coöperatie netto **€ {marge_over:+.3f}/kWh** over voor de clubkas."
        )

        st.subheader("2C. Ledenverloop-Stresstest (Uitval zonnedaken)")
        verloop_pct = adv.get("ledenverloop_risico_pct", 0.15)
        kas_na_verloop = res["kas_winst"] * (1.0 - verloop_pct)
        st.write(
            f"Als **{verloop_pct*100:.0f}%** van de zonnedaken wegvalt door verhuizing, daalt de bruto clubkas van **€ {res['kas_winst']:,.0f}/j** naar "
            f"**€ {kas_na_verloop:,.0f}/j** (vaste lasten: € {vaste_lasten:,.0f}/j → "
            f"{'✅ Nog steeds positief' if kas_na_verloop >= vaste_lasten else '⚠️ Onder vaste lasten — reservefonds aanbevolen'}).".replace(",", ".")
        )

        st.subheader("2D. Mijlpalen-Routekaart EC-HOe10 (Start → Groei → Volwassen)")
        df_mijlpalen = pd.DataFrame({
            "Fase / Mijlpaal": ["Mijlpaal 1: Startgroep (25 leden)", "Mijlpaal 2: Groei + Gymzaal (80 leden)", "Mijlpaal 3: Volwassen + Accu (160+ leden)"],
            "Hardware & Investering": ["Geen batterij (€ 0)", "SCE-zonnedak gymzaal (~48 kWp)", f"{defaults['accu_capaciteit_kwh']} kWh buurtbatterij achter 1 trafo"],
            "Focus Bestuur": ["Werving & contracten om | nieuwe energie", "SCE-subsidie & dakovereenkomst school", "Obligatie-uitgifte & PGS 37-1 vergunning"]
        })
        st.dataframe(df_mijlpalen, width="stretch", hide_index=True)
        
    # =================================================================
    # LUIKJE 3: BEWONERS (THUISBATTERIJ, SOCIALE SCHIJF & ALV-MATRIX)
    # =================================================================
    with st.expander("🚪 Luikje 3 — Bewoners & Ledenwerving (Thuisbatterij, Sociale Schijf & ALV-Matrix)", expanded=False):
        st.subheader("3A. Eerlijke Vergelijking: Eigen Thuisbatterij (10 kWh) vs. Meedoen in EC-HO")
        prijs_thuisbat = adv.get("thuisbatterij_10kwh_prijs", 5500.0)
        inkoop_bruto_thuis = (t_cfg["net_inkoop_kaal_om"] + t_cfg["energiebelasting_kwh"]) * t_cfg["btw_factor"]
        marge_per_kwh_thuis = max(0.05, inkoop_bruto_thuis - t_cfg["net_teruglever_vergoeding"])

        cycli_min = adv.get("thuisbatterij_cycli_min", 210)
        cycli_max = adv.get("thuisbatterij_cycli_max", 270)
        voordeel_thuis_laag = 10.0 * cycli_min * defaults["accu_rendement"] * marge_per_kwh_thuis
        voordeel_thuis_hoog = 10.0 * cycli_max * defaults["accu_rendement"] * marge_per_kwh_thuis
        tvt_thuis_laag = prijs_thuisbat / max(1.0, voordeel_thuis_hoog)
        tvt_thuis_hoog = prijs_thuisbat / max(1.0, voordeel_thuis_laag)

        df_thuis = pd.DataFrame({
            "Kenmerk": ["Investering door bewoner", "Onderhoud & Brandrisico thuis", "Jaarlijks voordeel (indicatief)", "Terugverdientijd bewoner"],
            "🏠 Eigen Thuisbatterij (10 kWh)": [
                f"€ {prijs_thuisbat:,.0f} eigen spaargeld".replace(",", "."),
                "Zelf verzekeren & risico in woning",
                f"€ {voordeel_thuis_laag:,.0f} – € {voordeel_thuis_hoog:,.0f} / jaar".replace(",", "."),
                f"{tvt_thuis_laag:.0f} – {tvt_thuis_hoog:.0f} jaar"
            ],
            "🤝 Meedoen met EC-HO (Route B)": [
                f"€ 0 (of vrijwillig obligatie à € {t_cfg['obligatie_waarde_euro']:.0f})",
                "Volledig ontzorgd (buiten op wijktrafo)",
                f"€ {max(0.0, kosten_smaak1_vast - b_totaal):,.0f} / jaar ({nota_title})".replace(",", "."),
                "Direct vanaf Dag 1"
            ]
        })
        st.dataframe(df_thuis, width="stretch", hide_index=True)

        st.subheader("3B. Sociale Verdeelsleutel ('Sociale Schijf' voor Kleine Verbruikers)")
        sociale_schijf_kwh = st.slider("Gegarandeerde eerste schijf goedkope buurstroom per lid (kWh/j):", 0, 1200, 600, step=100, key="adv_sociaal")
        voordeel_kwh_bruto = (t_cfg["net_inkoop_kaal_om"] - (t_cfg["vriendenprijs_p2p"] + t_cfg["cooperatie_marge_accu"])) * t_cfg["btw_factor"]
        extra_v1_soc = (min(v_db["V1_KLEIN"], sociale_schijf_kwh) * voordeel_kwh_bruto) - t_cfg["platform_vast_route_b"]
        st.write(
            f"Met een sociale basisschijf van **{sociale_schijf_kwh} kWh/jaar** per aansluiting bespaart een kleine verbruiker (V1) "
            f"gegarandeerd **€ {extra_v1_soc:+,.2f}/jaar** (ook bij een lagere wijk-Alfa)."
        )

        st.subheader("3C. Wervings-Quotum & ALV-Beslismatrix")
        zonnedaken_nu = max(1, int(totale_kwp / defaults["kwp_per_dak"]))
        ratio_afn_opw = totale_woningen / zonnedaken_nu
        q_min = adv.get("quotum_leden_per_dak_min", 2.5)
        q_max = adv.get("quotum_leden_per_dak_max", 4.0)
        st.info(
            f"🎯 **Wervings-vuistregel:** Momenteel is de verhouding **{ratio_afn_opw:.1f} huishoudens per zonnedak**. "
            f"Houd dit voor een gezonde vriendenprijs tussen **{q_min:.1f} en {q_max:.1f} huishoudens per zonnedak**.".replace(".", ",")
        )

        ref_gym_inv = 48.0 * gym_cfg.get("inv_euro_per_kwp", 950.0)
        ref_accu_inv = inv_netto if inv_netto > 0 else (defaults["accu_capaciteit_kwh"] * 480.0 * 0.70)
        df_alv = pd.DataFrame({
            "Criterium voor Ledenvergadering (ALV)": ["Investering Coöperatie", "Besparing Huidig Profiel", "Financieel Risico", "Starttijd"],
            "Voorstel A: Alleen Route B (Nu)": ["€ 0", f"€ {max(0.0, kosten_smaak1_vast - b_totaal):,.0f}/j".replace(",", "."), f"Minimaal (€ {vaste_lasten:,.0f}/j lasten)".replace(",", "."), "Direct (2027)"],
            "Voorstel B: Route B + Gymzaal SCE": [f"~€ {ref_gym_inv:,.0f} (SCE)".replace(",", "."), f"€ {max(0.0, kosten_smaak1_vast - b_totaal) + 25:,.0f}/j".replace(",", "."), "Laag (15j subsidie)", "6 – 9 maanden"],
            f"Voorstel C: Route B + {ui_bat_cap if ui_bat_cap > 0 else defaults['accu_capaciteit_kwh']} kWh Accu": [f"~€ {ref_accu_inv:,.0f} (netto)".replace(",", "."), f"€ {max(0.0, kosten_smaak1_vast - b_totaal) + 45:,.0f}/j".replace(",", "."), "Hoog (vergunning/verzekering)", "18 – 24 maanden"]
        })
        st.dataframe(df_alv, width="stretch", hide_index=True)
# =================================================================
    # LUIKJE 4: TECHNIEK, KWARTIER-HEATMAP, EPEX-UPLOAD & PGS 37-1 VEILIGHEID
    # =================================================================
    with st.expander("🚪 Luikje 4 — Techniek, Kwartier-Heatmap (365×24u), EPEX-Upload & PGS 37-1", expanded=False):
        st.subheader("4A. Jaar-Heatmap: Overschotten (Groen) vs. Tekorten (Rood)")
        netto_kw_365_24 = (np.sum(m_opwek, axis=1) - np.sum(m_verbruik, axis=1)).reshape(365, 24, 4).mean(axis=2) * 4.0
        fig_hm, ax_hm = plt.subplots(figsize=(9.5, 3.4))
        im = ax_hm.imshow(netto_kw_365_24.T, aspect="auto", origin="lower", cmap="RdYlGn", vmin=-40, vmax=40)
        plt.colorbar(im, ax=ax_hm, label="Netto vermogen (kW): Groen = Zon over, Rood = Tekort")
        ax_hm.set_xlabel("Dag van het jaar (1 = 1 jan, 180 = 1 jul, 365 = 31 dec)", fontweight="bold", fontsize=8)
        ax_hm.set_ylabel("Uur van de dag (0–23u)", fontweight="bold", fontsize=8)
        ax_hm.set_title("365×24u Energiebalans Holendrecht-Oost", fontweight="bold", fontsize=9.5)
        st.pyplot(fig_hm)

        st.subheader("4B. Fysieke Ruimte-, Geluid- & PGS 37-1 Veiligheidscheck (Gemeente / School)")
        if ui_bat_cap > 0:
            opp_m2 = adv.get("pgs37_opp_klein_m2", 12) if ui_bat_cap <= 100 else (adv.get("pgs37_opp_middel_m2", 24) if ui_bat_cap <= 300 else adv.get("pgs37_opp_groot_m2", 38))
            afstand_m = adv.get("pgs37_afstand_klein_m", 5.0) if ui_bat_cap <= 100 else adv.get("pgs37_afstand_groot_m", 7.5)
            geluid_db = adv.get("pgs37_geluid_middel_db", 52) if ui_bat_cap <= 250 else adv.get("pgs37_geluid_groot_db", 58)
            st.warning(
                f"📐 **Locatie-eisen voor {ui_bat_cap} kWh container:** "
                f"Benodigd grondoppervlak incl. hekwerk: **~{opp_m2} m²** | "
                f"Richtafstand PGS 37-1 tot gevel/school: **min. {afstand_m:.1f} meter** | "
                f"Brongeluid koeling: **~{geluid_db} dB(A)** (vereist geluidsarm nachtprofiel ≤ 40 dB(A) op erfgrens)."
            )
        else:
            st.success("✅ Geen fysieke container of PGS 37-1 vergunning nodig in Fase 1.")

        st.subheader("4C. Eigen EPEX Uurprijzen Uploaden (Optioneel .csv)")
        st.markdown(
            "Zonder eigen bestand gebruikt de simulator automatisch de ingebouwde Nederlandse referentieprijzen.<br/>"
            "• **Waar downloaden?** Haal gratis een jaarbestand (8.760 uurprijzen NL) op via "
            "[Energy-Charts.info (Day-Ahead NL)](https://energy-charts.info) "
            "(*Export → CSV*; prijzen in €/MWh worden automatisch omgerekend naar €/kWh).<br/>"
            "• **Hoe gebruiken?** Klik hieronder op **Browse files / Upload** en selecteer jouw gedownloade `.csv`-bestand.",
            unsafe_allow_html=True
        )
        up_csv = st.file_uploader("Selecteer één EPEX-prijzenbestand (.csv met 8.760 uurwaarden):", type=["csv"], key="adv_csv")

        if up_csv is not None:
            try:
                df_up = pd.read_csv(up_csv)
                num_cols = df_up.select_dtypes(include=[np.number]).columns
                if len(num_cols) > 0:
                    waarden = df_up[num_cols].dropna().to_numpy(dtype=float)
                    if np.mean(np.abs(waarden)) > 5.0:
                        waarden = waarden / 1000.0
                    st.session_state["custom_epex_8760"] = waarden[:8760]
                    st.success(f"✅ CSV ingeladen ({len(waarden[:8760])} uurwaarden | gemiddelde: € {np.mean(waarden[:8760]):.4f}/kWh).")
                else:
                    st.warning("⚠️ Geen numerieke kolom gevonden in het CSV-bestand.")
            except Exception as err:
                st.error(f"Fout bij lezen CSV: {err}")

    # =================================================================
    # LUIKJE 5: TORNADO-ANALYSE, BREEKPUNTEN & AUTO-TUNE VASTE GROEP
    # =================================================================
    with st.expander("🚪 Luikje 5 — Gevoeligheids-Tornado, Breekpunten & Auto-Tune (Ideale Accu/PV)", expanded=False):
        st.subheader("5A. Gevoeligheids-Tornado (Schommeling per Variabele)")
        basis_kas = res["kas_winst"]
        schommel = adv.get("tornado_schommeling_pct", 0.20)
        factoren = ["Coöperatiemarge (€/kWh)", "Aantal Zonnedaken (kWp)", "Energiebelasting 2027", "Vaste Beheerkosten"]
        impact_laag = [-basis_kas * schommel, -basis_kas * (schommel * 0.8), -basis_kas * (schommel * 0.4), -vaste_lasten * schommel]
        impact_hoog = [+basis_kas * schommel, +basis_kas * (schommel * 0.85), +basis_kas * (schommel * 0.4), +vaste_lasten * schommel]

        fig_tor, ax_tor = plt.subplots(figsize=(8.5, 3.0))
        y_pos = np.arange(len(factoren))
        ax_tor.barh(y_pos, impact_laag, color="#ef4444", alpha=0.85, label=f"-{schommel*100:.0f}% ongunstig")
        ax_tor.barh(y_pos, impact_hoog, color="#16a34a", alpha=0.85, label=f"+{schommel*100:.0f}% gunstig")
        ax_tor.set_yticks(y_pos)
        ax_tor.set_yticklabels(factoren, fontweight="bold", fontsize=8)
        ax_tor.axvline(0, color="black", linewidth=0.9)
        ax_tor.set_xlabel("Effect op Netto Clubkas (€ / jaar)", fontweight="bold", fontsize=8)
        ax_tor.set_title("Gevoeligheids-Tornado: Welke knop telt het zwaarst?", fontweight="bold", fontsize=9.5)
        ax_tor.grid(True, axis="x", linestyle=":")
        ax_tor.legend(fontsize=8)
        st.pyplot(fig_tor)

        st.subheader("5B. Exacte Breekpunten & Auto-Tune voor jouw Vaste Groep Leden")
        p2p_vol = max(1.0, res["p2p_totaal"])
        breekpunt_marge = vaste_lasten / p2p_vol
        gem_verbruik_lid = v_db["V2_GEMIDDELD"]
        opbrengst_kwp = adv.get("autotune_kwh_per_kwp", 880.0)
        accu_per_kwp = adv.get("autotune_accu_per_kwp", 1.6)

        opt_kwp_advies = round((totale_woningen * gem_verbruik_lid * 0.45) / opbrengst_kwp, 1)
        opt_accu_advies = int(round((opt_kwp_advies * accu_per_kwp) / 25.0) * 25)
        st.info(
            f"🧮 **Breekpunt-Scanner:** Om uit de vaste kosten (€ {vaste_lasten:,.0f}/j) te komen bij dit gedeelde volume ({p2p_vol:,.0f} kWh/j) "
            f"is een minimale coöperatiemarge van **€ {breekpunt_marge:.4f}/kWh** nodig.\n\n"
            f"🎯 **Auto-Tune Advies voor jouw vaste groep van {totale_woningen} leden:** "
            f"Ideaal zonvermogen = **~{opt_kwp_advies:.0f} kWp** (~{math.ceil(opt_kwp_advies / defaults['kwp_per_dak'])} zonnedaken) | "
            f"Bijpassende buurtbatterij voor Fase 2 = **~{min(650, opt_accu_advies)} kWh**.".replace(",", ".")
        )
    # =================================================================
    # LUIKJE 6: OVERSTAP-DATUM, BESTUURS-UREN, SUBSIDIES & HOMEWIZARD BEAMER
    # =================================================================
    with st.expander("🚪 Luikje 6 — Grootbeeld Presentatiestand (HomeWizard-Cirkels), Overstapdatum & Bestuursuren", expanded=False):
        st.subheader("6A. Grootbeeld Presentatiestand (HomeWizard-stijl Kleur-Cirkels voor Beamer)")
        fig_hw, (ax_c1, ax_c2, ax_c3) = plt.subplots(1, 3, figsize=(10.5, 3.3))

        kleur_alfa = "#16a34a" if pool_alfa >= 35 else ("#f59e0b" if pool_alfa >= 20 else "#dc2626")
        kleur_beta = "#16a34a" if pool_beta >= 65 else ("#f59e0b" if pool_beta >= 45 else "#dc2626")
        netto_kas_tot = res["kas_winst"] - vaste_lasten - extra_accu_lasten - (res["inv_bat"] / defaults["accu_afschrijving_jaar"])
        kleur_kas = "#16a34a" if netto_kas_tot >= 0 else "#dc2626"

        _teken_homewizard_cirkel(ax_c1, "1. Autonomie (Alfa)", pool_alfa, 100.0, "%", "Eigen buurtstroom", kleur_alfa)
        _teken_homewizard_cirkel(ax_c2, "2. Zon-Benutting (Bèta)", pool_beta, 100.0, "%", "Blijft in de wijk", kleur_beta)
        _teken_homewizard_cirkel(ax_c3, "3. Bruto Clubkas", res["kas_winst"], max(2500.0, res["kas_winst"] * 1.2), " €", "Per jaar in kas", kleur_kas)

        plt.tight_layout()
        st.pyplot(fig_hw)

        st.subheader("6B. Overstap-Datum Simulator & Vrijwilligers-Uren Meter")
        ov_c1, ov_c2 = st.columns(2)
        with ov_c1:
            start_maand = st.selectbox("Instapmaand nieuw lid:", ["Januari", "Maart (Beste moment vóór lentezon)", "Juli", "Oktober"], key="adv_maand")
            factor_mnd = {"Januari": 1.0, "Maart (Beste moment vóór lentezon)": 0.90, "Juli": 0.55, "Oktober": 0.20}[start_maand]
            winst_gebroken = max(0.0, kosten_smaak1_vast - b_totaal) * factor_mnd
            st.write(f"📅 Verwacht voordeel in eerste (gebroken) jaar bij instap in **{start_maand}**: **€ {winst_gebroken:,.2f}**.".replace(",", "."))

        with ov_c2:
            uren_per_jaar = (
                adv.get("bestuur_basis_uren_jaar", 45.0)
                + (totale_woningen * adv.get("bestuur_uren_per_lid", 1.2))
                + (adv.get("bestuur_uren_batterij", 40.0) if ui_bat_cap > 0 else 0.0)
            )
            grens_ondersteuning = adv.get("grens_betaalde_ondersteuning", 120)
            st.write(
                f"⏱️ **Geschatte bestuurstijd:** **~{uren_per_jaar:.0f} uur/jaar** (~{uren_per_jaar/52:.1f} uur/week). "
                f"{f'⚠️ Boven {grens_ondersteuning} leden is betaalde administratieve ondersteuning aan te raden.' if totale_woningen > grens_ondersteuning else '✅ Goed behapbaar met vrijwillig bestuur.'}"
            )

        st.subheader("6C. Subsidie-Stapelaar Amsterdam (Check op Dubbele Subsidie)")
        sub_akef = st.checkbox("Amsterdams Klimaat & Energiefonds (AKEF lening/fonds)", value=True, key="adv_akef")
        sub_sce = st.checkbox("Landelijke SCE-subsidie (Gymzaaldak)", value=True, key="adv_sce")
        sub_buurt = st.checkbox("Stadsdeel Zuidoost Buurtbudget (opstartkosten)", value=True, key="adv_buurt")
        if sub_akef and sub_sce:
            st.info("ℹ️ **Stapel-check:** AKEF-financiering en SCE-subsidie op het gymzaaldak mogen gecombineerd worden, mits de totale overheidssteun onder het staatssteun-plafond blijft.")
            