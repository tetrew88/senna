"""extra import"""
import unittest

"""core imports"""
from classes.events.systemEvents.systemComponentEvents.systemComponentStorageEvents.systemComponentUnregistered import *
from tests.commons.commonTargetEventTests_f import *

class Test_systemComponentUnregistered_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the SystemComponentUnregistered

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = SystemComponentUnregistered
    target = SystemComponentTarget()
