"""extra import"""
import unittest

"""core imports"""
from classes.events.elementStorageEvents.elementStorageStorageEvents.elementStorageLoaded import *
from tests.commons.commonTargetEventTests_f import *

class Test_elementStorageLoaded_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the ElementStorageLoaded

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = ElementStorageLoaded
    target = ElementStorageTarget()