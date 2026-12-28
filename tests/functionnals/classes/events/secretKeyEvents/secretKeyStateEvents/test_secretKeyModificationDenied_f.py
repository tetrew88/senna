"""extra import"""
import unittest

"""core imports"""
from classes.events.secretKeyEvents.secretKeyStateEvents.secretKeyModificationDenied import *
from tests.commons.commonTargetEventTests_f import *

class Test_secretKeyModificationDenied_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the SecretKeyModificationDenied

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = SecretKeyModificationDenied
    target = SecretKeyTarget()
