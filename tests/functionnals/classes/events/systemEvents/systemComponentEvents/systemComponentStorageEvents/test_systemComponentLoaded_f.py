"""extra import"""
import unittest

"""core imports"""
from classes.events.systemEvents.systemComponentEvents.systemComponentStorageEvents.systemComponentLoaded import *
from tests.commons.commonTargetEventTests_f import *

class Test_systemComponentLoaded_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the SystemComponentLoaded

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = SystemComponentLoaded
    target = SystemComponentTarget()
