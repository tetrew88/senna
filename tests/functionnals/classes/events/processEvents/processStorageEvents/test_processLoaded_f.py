"""extra import"""
import unittest

"""core imports"""
from classes.events.processEvents.processStorageEvents.processLoaded import *
from tests.commons.commonTargetEventTests_f import *

class Test_processLoaded_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the ProcessLoaded

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = ProcessLoaded
    target = ProcessTarget()
