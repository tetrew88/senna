"""extra import"""
import unittest

"""core imports"""
from classes.events.fileEvents.secretKeyFileEvents.secretKeyFileComparisonEvents.secretKeyFileDiffChecked import *
from tests.commons.commonTargetEventTests_s import *

class Test_secretKeyFileDiffChecked_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the SecretKeyFileDiffChecked

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = SecretKeyFileDiffChecked
    target = SecretKeyFileTarget()
