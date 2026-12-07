package com.example.sizinpaketadiniz;



import java.util.ArrayList;
import java.util.HashMap;
import java.util.List;
import java.util.Map;

    public class crefition {

        static Map<Character, char[]> harfMap = new HashMap<>();

        public static void main(String[] args) {


            harfMap.put('c', new char[]{'c', 'ç'});
            harfMap.put('e', new char[]{'e', 'é', 'è'});
            harfMap.put('i', new char[]{'i', 'î'});
            harfMap.put('o', new char[]{'o', 'ô'});
            harfMap.put('a', new char[]{'a', 'â'});

            String kelime = "crefition";

            List<String> sonuc = new ArrayList<>();
            uret(kelime, 0, new StringBuilder(), sonuc);

            sonuc.stream().forEach((s) -> {
                System.out.println(s);
            });

            System.out.println("Toplam varyasyon: " + sonuc.size());
        }

        static void uret(String kelime, int index, StringBuilder sb, List<String> sonuc) {

            if (index == kelime.length()) {
                sonuc.add(sb.toString());
                return;
            }

            char harf = kelime.charAt(index);

            if (harfMap.containsKey(harf)) {
                for (char alternatif : harfMap.get(harf)) {
                    sb.append(alternatif);
                    uret(kelime, index + 1, sb, sonuc);
                    sb.deleteCharAt(sb.length() - 1);
                }
            } else {
                sb.append(harf);
                uret(kelime, index + 1, sb, sonuc);
                sb.deleteCharAt(sb.length() - 1);
            }
        }
    }

