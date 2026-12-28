"""extra import"""
import unittest

"""core imports"""
from classes.events.modEvents.modStorageEvents.modUnregistered import *
from tests.commons.commonTargetEventTests_f import *

class Test_modUnregistered_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the ModUnregistered

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = ModUnregistered
    target = ModTarget()
