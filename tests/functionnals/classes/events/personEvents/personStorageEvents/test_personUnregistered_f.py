"""extra import"""
import unittest

"""core imports"""
from classes.events.personEvents.personStorageEvents.personUnregistered import *
from tests.commons.commonTargetEventTests_f import *

class Test_personUnregistered_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the PersonUnregistered

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = PersonUnregistered
    target = PersonTarget()
