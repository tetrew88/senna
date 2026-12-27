"""extra import"""
import unittest

"""core imports"""
from classes.events.systemEvents.systemStorageEvents.systemLoaded import *
from tests.commons.commonTargetEventTests_f import *

class Test_systemLoaded_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the SystemLoaded

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = SystemLoaded
    target = SystemTarget()
