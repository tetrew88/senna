"""extra import"""
import unittest

"""core imports"""
from classes.events.personAccessEvents.personAccessStorageEvents.personAccessLoaded import *
from tests.commons.commonTargetEventTests_f import *

class Test_personAccessLoaded_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the PersonAccessLoaded

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = PersonAccessLoaded
    target = PersonAccessTarget()
