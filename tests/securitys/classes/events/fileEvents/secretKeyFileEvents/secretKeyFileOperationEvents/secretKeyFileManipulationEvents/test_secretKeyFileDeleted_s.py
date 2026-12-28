"""extra import"""
import unittest

"""core imports"""
from classes.events.fileEvents.secretKeyFileEvents.secretKeyFileOperationEvents.secretKeyFileManipulationEvents.secretKeyFileDeleted import *
from tests.commons.commonTargetEventTests_s import *

class Test_secretKeyFileDeleted_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the SecretKeyFileDeleted

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = SecretKeyFileDeleted
    target = SecretKeyFileTarget()
