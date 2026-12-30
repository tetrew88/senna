"""extra import"""
import unittest

"""core imports"""
from classes.events.elementStorageEvents.elementStorageLifeCycleEvents.elementStorageExpired import *
from tests.commons.commonTargetEventTests_f import *

class Test_elementStorageExpired_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the ElementStorageExpired

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = ElementStorageExpired
    target = ElementStorageTarget()