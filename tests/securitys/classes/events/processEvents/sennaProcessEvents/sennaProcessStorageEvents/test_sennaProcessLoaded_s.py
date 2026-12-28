"""extra import"""
import unittest

"""core imports"""
from classes.events.processEvents.sennaProcessEvents.sennaProcessStorageEvents.sennaProcessLoaded import *
from tests.commons.commonTargetEventTests_s import *

class Test_sennaProcessLoaded_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the SennaProcessLoaded

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = SennaProcessLoaded
    target = SennaProcessTarget()
