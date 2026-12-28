"""extra import"""
import unittest

"""core imports"""
from classes.events.fileEvents.secretKeyFileEvents.secretKeyFileStateEvents.secretKeyFileDisabled import *
from tests.commons.commonTargetEventTests_f import *

class Test_secretKeyFileDisabled_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the SecretKeyFileDisabled

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = SecretKeyFileDisabled
    target = SecretKeyFileTarget()
