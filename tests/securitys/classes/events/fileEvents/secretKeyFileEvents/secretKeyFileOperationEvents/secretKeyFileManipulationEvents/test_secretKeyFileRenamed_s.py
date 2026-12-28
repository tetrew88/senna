"""extra import"""
import unittest

"""core imports"""
from classes.events.fileEvents.secretKeyFileEvents.secretKeyFileOperationEvents.secretKeyFileManipulationEvents.secretKeyFileRenamed import *
from tests.commons.commonTargetEventTests_s import *

class Test_secretKeyFileRenamed_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the SecretKeyFileRenamed

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = SecretKeyFileRenamed
    target = SecretKeyFileTarget()
