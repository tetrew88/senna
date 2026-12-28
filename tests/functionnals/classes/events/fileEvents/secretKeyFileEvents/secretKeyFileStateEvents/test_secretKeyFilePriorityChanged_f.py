"""extra import"""
import unittest

"""core imports"""
from classes.events.fileEvents.secretKeyFileEvents.secretKeyFileStateEvents.secretKeyFilePriorityChanged import *
from tests.commons.commonTargetEventTests_f import *

class Test_secretKeyFilePriorityChanged_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the SecretKeyFilePriorityChanged

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = SecretKeyFilePriorityChanged
    target = SecretKeyFileTarget()
