"""extra import"""
import unittest

"""core imports"""
from classes.events.elementStorageEvents.elementStorageAccessEvents.elementStorageInspected import *
from tests.commons.commonTargetEventTests_f import *

class Test_elementStorageInspected_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the ElementStorageInspected

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = ElementStorageInspected
    target = ElementStorageTarget()