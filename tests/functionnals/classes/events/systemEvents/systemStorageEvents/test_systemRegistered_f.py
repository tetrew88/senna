"""extra import"""
import unittest

"""core imports"""
from classes.events.systemEvents.systemStorageEvents.systemRegistered import *
from tests.commons.commonTargetEventTests_f import *

class Test_systemRegistered_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the SystemRegistered

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = SystemRegistered
    target = SystemTarget()
