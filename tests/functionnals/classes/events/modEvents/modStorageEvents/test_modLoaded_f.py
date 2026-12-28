"""extra import"""
import unittest

"""core imports"""
from classes.events.modEvents.modStorageEvents.modLoaded import *
from tests.commons.commonTargetEventTests_f import *

class Test_modLoaded_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the ModLoaded

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = ModLoaded
    target = ModTarget()
