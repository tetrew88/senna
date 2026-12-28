"""extra import"""
import unittest

"""core imports"""
from classes.events.fileEvents.secretKeyFileEvents.secretKeyFileOperationEvents.secretKeyFileManipulationEvents.secretKeyFileCopied import *
from tests.commons.commonTargetEventTests_s import *

class Test_secretKeyFileCopied_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the SecretKeyFileCopied

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = SecretKeyFileCopied
    target = SecretKeyFileTarget()
