"""extra import"""
import unittest

"""core imports"""
from classes.events.processEvents.processStorageEvents.processRegistered import *
from tests.commons.commonTargetEventTests_f import *

class Test_processRegistered_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the ProcessRegistered

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = ProcessRegistered
    target = ProcessTarget()
