"""extra import"""
import unittest

"""core imports"""
from classes.events.modEvents.modStorageEvents.modRegistered import *
from tests.commons.commonTargetEventTests_f import *

class Test_modRegistered_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the ModRegistered

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = ModRegistered
    target = ModTarget()
