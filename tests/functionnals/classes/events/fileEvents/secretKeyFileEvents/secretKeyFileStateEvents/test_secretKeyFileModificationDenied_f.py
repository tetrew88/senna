"""extra import"""
import unittest

"""core imports"""
from classes.events.fileEvents.secretKeyFileEvents.secretKeyFileStateEvents.secretKeyFileModificationDenied import *
from tests.commons.commonTargetEventTests_f import *

class Test_secretKeyFileModificationDenied_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the SecretKeyFileModificationDenied

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = SecretKeyFileModificationDenied
    target = SecretKeyFileTarget()
