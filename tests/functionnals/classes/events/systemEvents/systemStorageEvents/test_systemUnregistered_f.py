"""extra import"""
import unittest

"""core imports"""
from classes.events.systemEvents.systemStorageEvents.systemUnregistered import *
from tests.commons.commonTargetEventTests_f import *

class Test_systemUnregistered_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the SystemUnregistered

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = SystemUnregistered
    target = SystemTarget()
