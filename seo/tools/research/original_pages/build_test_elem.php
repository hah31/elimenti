<?php require __DIR__.'/common.php'; $n=0; $id=function()use(&$n){return substr(md5('e'.$n++),0,7);};
$ty=fn($f,$s,$w='400')=>['typography_typography'=>'custom','typography_font_family'=>$f,'typography_font_size'=>['unit'=>'px','size'=>$s],'typography_font_weight'=>$w]; $D='Libre Caslon Display';$S='Hanken Grotesk';
$w=fn($t,$s)=>['id'=>$id(),'elType'=>'widget','widgetType'=>$t,'settings'=>$s,'elements'=>[]];
$H=fn($t,$l='h2',$sz=44,$c='#1D1E1B')=>$w('heading',['title'=>$t,'header_size'=>$l,'title_color'=>$c]+$ty($D,$sz));
$P=fn($t,$c='#1D1E1B')=>$w('text-editor',['editor'=>"<p>$t</p>",'text_color'=>$c]+$ty($S,17));
$I=fn($k,$cap='')=>$w('image',['image'=>$M[$k],'image_size'=>'full']+($cap?['caption_source'=>'custom','caption'=>$cap]:[]));
$C=fn($e,$s=[],$inner=true)=>['id'=>$id(),'elType'=>'container','isInner'=>$inner,'settings'=>$s+['flex_direction'=>'column'],'elements'=>$e];
$row=fn($cs,$s=[])=>$C(array_map(fn($c)=>$C($c,['width'=>['unit'=>'%','size'=>floor(100/count($cs))-1],'width_mobile'=>['unit'=>'%','size'=>100]]),$cs),['flex_direction'=>'row','flex_direction_mobile'=>'column','content_width'=>'boxed']+$s,false);
$pad=['padding'=>['unit'=>'px','top'=>'80','right'=>'40','bottom'=>'80','left'=>'40','isLinked'=>false]];
$btn=$w('button',['text'=>'Start an inquiry','link'=>['url'=>'/inquire/'],'background_color'=>'#F3EFE8','button_text_color'=>'#1D1E1B']+$ty($S,16));
$d=[$C([$I('hero-1600','The Hillside House, Western Springs. Living room.')],[],false),$row([[$H($T['h1'],'h1',64)],[$P($T['p1']),$P($T['p2'])]]),
 $row([[$I('living-1600'),$I('mantel-1600')],[$P('Featured project'),$H('The Hillside House'),$P($T['fm']),$P($T['fp']),$P('<a href="/hillside-house/">See the project</a>')]]),
 $C([$P('Selected rooms'),$H('Recent work')],[],false),$row([[$I($rooms[0][0],$rooms[0][1])],[$I($rooms[1][0],$rooms[1][1])]]),$row([[$I($rooms[2][0],$rooms[2][1])],[$I($rooms[3][0],$rooms[3][1])],[$I($rooms[4][0],$rooms[4][1])]]),
 $C([$H($T['st'])],['background_background'=>'classic','background_color'=>'#E8E1D5']+$pad,false),$C([$P('How we work'),$H('Four phases, in writing'),$P($T['pp'].' <a href="/inquire/">The full process</a>')],[],false),
 $row(array_map(fn($x)=>[$P($x[0]),$H($x[1],'h3',26),$P($x[2]),$P($x[3])],$phases)),
 $C([$P('Inquire','#E9E6DA'),$H('Tell us about your house','h2',44,'#E9E6DA'),$P($T['bp'],'#E9E6DA'),$btn],['background_background'=>'classic','background_color'=>'#3E4B3A']+$pad,false),
 $row([[$P('Harrow &amp; Finch Interiors'),$P($T['ft'])],[$P($T['f2'])],[$P('<a href="/projects/">The Hillside House</a><br><a href="/process/">Process</a><br><a href="/inquire/">Inquire</a>')]])];
$pid=wp_insert_post(['post_type'=>'page','post_status'=>'publish','post_title'=>'Home']); foreach(['Projects','Process','Inquire'] as $t) wp_insert_post(['post_type'=>'page','post_status'=>'publish','post_title'=>$t]);
update_post_meta($pid,'_elementor_edit_mode','builder'); update_post_meta($pid,'_elementor_template_type','wp-page'); update_post_meta($pid,'_elementor_version',ELEMENTOR_VERSION); update_post_meta($pid,'_wp_page_template','elementor_header_footer');
update_post_meta($pid,'_elementor_data',wp_slash(wp_json_encode($d))); update_post_meta($pid,'_elementor_page_settings',['background_background'=>'classic','background_color'=>'#F3EFE8','hide_title'=>'yes']);
update_option('show_on_front','page'); update_option('page_on_front',$pid); \Elementor\Plugin::$instance->files_manager->clear_cache(); echo "ok $pid ".ELEMENTOR_VERSION;
