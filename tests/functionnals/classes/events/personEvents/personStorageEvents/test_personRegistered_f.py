"""extra import"""
import unittest

"""core imports"""
from classes.events.personEvents.personStorageEvents.personRegistered import *
from tests.commons.commonTargetEventTests_f import *

class Test_personRegistered_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the PersonRegistered

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = PersonRegistered
    target = PersonTarget()
