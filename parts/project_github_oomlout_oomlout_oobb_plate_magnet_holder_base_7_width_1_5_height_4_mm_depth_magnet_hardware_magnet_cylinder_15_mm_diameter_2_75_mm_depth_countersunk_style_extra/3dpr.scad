$fn = 50;


difference() {
	union() {
		hull() {
			translate(v = [-47.0000000000, 5.7500000000, 0]) {
				cylinder(h = 4, r = 5);
			}
			translate(v = [47.0000000000, 5.7500000000, 0]) {
				cylinder(h = 4, r = 5);
			}
			translate(v = [-47.0000000000, -5.7500000000, 0]) {
				cylinder(h = 4, r = 5);
			}
			translate(v = [47.0000000000, -5.7500000000, 0]) {
				cylinder(h = 4, r = 5);
			}
		}
	}
	union() {
		translate(v = [45.0000000000, 0, 4]) {
			rotate(a = [0, 0, 0]) {
				difference() {
					union() {
						#translate(v = [0, 0, -4.0000000000]) {
							cylinder(h = 4, r = 1.5000000000);
						}
						#translate(v = [0, 0, -1.9000000000]) {
							cylinder(h = 1.9000000000, r1 = 1.8000000000, r2 = 3.6000000000);
						}
						#translate(v = [0, 0, -4.0000000000]) {
							cylinder(h = 4, r = 1.8000000000);
						}
						#translate(v = [0, 0, -4.0000000000]) {
							cylinder(h = 4, r = 1.5000000000);
						}
					}
					union();
				}
			}
		}
		translate(v = [-45.0000000000, 0, 4]) {
			rotate(a = [0, 0, 0]) {
				difference() {
					union() {
						#translate(v = [0, 0, -4.0000000000]) {
							cylinder(h = 4, r = 1.5000000000);
						}
						#translate(v = [0, 0, -1.9000000000]) {
							cylinder(h = 1.9000000000, r1 = 1.8000000000, r2 = 3.6000000000);
						}
						#translate(v = [0, 0, -4.0000000000]) {
							cylinder(h = 4, r = 1.8000000000);
						}
						#translate(v = [0, 0, -4.0000000000]) {
							cylinder(h = 4, r = 1.5000000000);
						}
					}
					union();
				}
			}
		}
		#translate(v = [-33.7500000000, 0, 0.0000000000]) {
			cylinder(h = 2.7500000000, r = 7.5000000000);
		}
		#translate(v = [-11.2500000000, 0, 0.0000000000]) {
			cylinder(h = 2.7500000000, r = 7.5000000000);
		}
		#translate(v = [11.2500000000, 0, 0.0000000000]) {
			cylinder(h = 2.7500000000, r = 7.5000000000);
		}
		#translate(v = [33.7500000000, 0, 0.0000000000]) {
			cylinder(h = 2.7500000000, r = 7.5000000000);
		}
	}
}