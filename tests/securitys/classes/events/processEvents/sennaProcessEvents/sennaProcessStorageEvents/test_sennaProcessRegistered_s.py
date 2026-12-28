"""extra import"""
import unittest

"""core imports"""
from classes.events.processEvents.sennaProcessEvents.sennaProcessStorageEvents.sennaProcessRegistered import *
from tests.commons.commonTargetEventTests_s import *

class Test_sennaProcessRegistered_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the SennaProcessRegistered

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = SennaProcessRegistered
    target = SennaProcessTarget()
