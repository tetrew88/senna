"""extra import"""
import unittest

"""core imports"""
from classes.events.elementStorageEvents.elementStorageLifeCycleEvents.elementStorageCloned import *
from tests.commons.commonTargetEventTests_f import *

class Test_elementStorageCloned_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the ElementStorageCloned

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = ElementStorageCloned
    target = ElementStorageTarget()