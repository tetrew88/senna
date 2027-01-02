"""extra import"""
import unittest

"""core imports"""
from classes.events.personEvents.personStorageEvents.personLoaded import *
from tests.commons.commonTargetEventTests_f import *

class Test_personLoaded_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the PersonLoaded

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = PersonLoaded
    target = PersonTarget()
