"""extra import"""
import unittest

"""core imports"""
from classes.events.processEvents.processStorageEvents.processUnregistered import *
from tests.commons.commonTargetEventTests_f import *

class Test_processUnregistered_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the ProcessUnregistered

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = ProcessUnregistered
    target = ProcessTarget()
