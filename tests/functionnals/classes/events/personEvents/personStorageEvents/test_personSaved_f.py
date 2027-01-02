"""extra import"""
import unittest

"""core imports"""
from classes.events.personEvents.personStorageEvents.personSaved import *
from tests.commons.commonTargetEventTests_f import *

class Test_personSaved_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the PersonSaved

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = PersonSaved
    target = PersonTarget()
