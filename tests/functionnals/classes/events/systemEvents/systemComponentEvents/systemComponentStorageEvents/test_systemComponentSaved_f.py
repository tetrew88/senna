"""extra import"""
import unittest

"""core imports"""
from classes.events.systemEvents.systemComponentEvents.systemComponentStorageEvents.systemComponentSaved import *
from tests.commons.commonTargetEventTests_f import *

class Test_systemComponentSaved_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the SystemComponentSaved

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = SystemComponentSaved
    target = SystemComponentTarget()
