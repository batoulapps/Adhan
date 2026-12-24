# Adhan
*High precision prayer time library*

Adhan is a well tested and well documented library for calculating Islamic prayer times implemented in different
languages and platforms.

All astronomical calculations are high precision equations directly from the book 
[“Astronomical Algorithms” by Jean Meeus](http://www.willbell.com/math/mc1.htm). This book is recommended 
by the Astronomical Applications Department of the U.S. Naval Observatory and the Earth System Research Laboratory 
of the National Oceanic and Atmospheric Administration.

## Calculation references

The [reference collection](References/README.md) records the sources, calculation choices and timetable comparisons for Singapore, Malaysia, Kelantan and Indonesia. It includes instructions for reproducing the studies across changes to the library.

## Repositories

- ### [adhan-swift](https://github.com/batoulapps/adhan-swift) 
   - Swift implementation
- ### [adhan-js](https://github.com/batoulapps/adhan-js)
   - JavaScript implementation
- ### [adhan-kotlin](https://github.com/batoulapps/adhan-kotlin)
   - Kotlin implementation
 - ### [adhan-testdata](https://github.com/batoulapps/adhan-testdata)
   - Shared compilation of prayer times for all implementations to test against

## Additional Implementations

- ### [Adhan-csharp](https://github.com/davidpet86/Adhan-csharp) 
   - C# implementation developed by [davidpet86](https://github.com/davidpet86)
- ### [adhan-c](https://github.com/radcheb/Adhan/tree/master/C/adhan) 
   - C implementation developed by [radcheb](https://github.com/radcheb)
- ### [salah](https://github.com/insha/salah) 
   - Rust implementation developed by [insha](https://github.com/insha)
- ### [adhan-dart](https://github.com/iamriajul/adhan-dart)
   - Dart implementation developed by [iamriajul](https://github.com/iamriajul)
- ### [adhanpy](https://github.com/alphahm/adhanpy)
   - Python implementation developed by [alphahm](https://github.com/alphahm)
- ### [adhango](https://github.com/mnadev/adhango)
   - Go implementation developed by [mnadev](https://github.com/mnadev)

## Discussion & Issues

Issues and feature requests that pertain to all the different platforms (such as a new calculation method) should be
discussed in this repository. Discussions of adding a new language/platform implementation can also be posted here. 
Any issues related to bugs in a specific platform should be discussed in that platform's repository. Likewise, 
pull requests for supporting new platform and/or language features can be opened directly in that platform's repository.

## Contributing

Adhan is made publicly available to provide a well tested and well documented library for Islamic prayer times to all 
developers. We accept feature contributions provided that they are properly documented and include the appropriate 
unit tests. We are also looking for contributions in the form of prayer times for different locations. We do ask that 
the source of the comparison values be properly documented. Pull requests for prayer times can be submitted to 
[adhan-testdata](https://github.com/batoulapps/adhan-testdata). Pull requests for features and/or fixes for a specific language 
should be submitted to the appropriate repository.

## License

Adhan is available under the MIT license. See the LICENSE file for more info.
