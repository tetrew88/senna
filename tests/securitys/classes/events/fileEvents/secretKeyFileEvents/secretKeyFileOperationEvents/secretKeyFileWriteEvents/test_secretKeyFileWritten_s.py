"""extra import"""
import unittest

"""core imports"""
from classes.events.fileEvents.secretKeyFileEvents.secretKeyFileOperationEvents.secretKeyFileWriteEvents.secretKeyFileWritten import *
from tests.commons.commonTargetEventTests_s import *

class Test_secretKeyFileWritten_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the SecretKeyFileWritten

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = SecretKeyFileWritten
    target = SecretKeyFileTarget()
