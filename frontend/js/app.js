import Alpine from "alpinejs";
import persist from "@alpinejs/persist";
import _, {map} from "underscore";

Alpine.plugin(persist);

window._ = _
window.Alpine = Alpine;

Alpine.start();

