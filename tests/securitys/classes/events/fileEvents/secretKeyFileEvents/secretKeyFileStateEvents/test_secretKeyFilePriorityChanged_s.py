"""extra import"""
import unittest

"""core imports"""
from classes.events.fileEvents.secretKeyFileEvents.secretKeyFileStateEvents.secretKeyFilePriorityChanged import *
from tests.commons.commonTargetEventTests_s import *

class Test_secretKeyFilePriorityChanged_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the SecretKeyFilePriorityChanged

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = SecretKeyFilePriorityChanged
    target = SecretKeyFileTarget()
