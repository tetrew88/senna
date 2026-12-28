"""extra import"""
import unittest

"""core imports"""
from classes.events.fileEvents.secretKeyFileEvents.secretKeyFileOperationEvents.secretKeyFileManipulationEvents.secretKeyFileMoved import *
from tests.commons.commonTargetEventTests_s import *

class Test_secretKeyFileMoved_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the SecretKeyFileMoved

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = SecretKeyFileMoved
    target = SecretKeyFileTarget()
