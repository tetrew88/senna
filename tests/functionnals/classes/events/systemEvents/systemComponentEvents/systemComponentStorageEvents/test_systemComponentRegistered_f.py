"""extra import"""
import unittest

"""core imports"""
from classes.events.systemEvents.systemComponentEvents.systemComponentStorageEvents.systemComponentRegistered import *
from tests.commons.commonTargetEventTests_f import *

class Test_systemComponentRegistered_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the SystemComponentRegistered

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = SystemComponentRegistered
    target = SystemComponentTarget()
