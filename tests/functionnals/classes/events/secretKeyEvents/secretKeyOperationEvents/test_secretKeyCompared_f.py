"""extra import"""
import unittest

"""core imports"""
from classes.events.secretKeyEvents.secretKeyOperationEvents.secretKeyCompared import *
from tests.commons.commonTargetEventTests_f import *

class Test_secretKeyCompared_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the SecretKeyCompared

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = SecretKeyCompared
    target = SecretKeyTarget()
