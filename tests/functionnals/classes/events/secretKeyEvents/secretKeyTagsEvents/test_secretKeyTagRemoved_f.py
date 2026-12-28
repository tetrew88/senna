"""extra import"""
import unittest

"""core imports"""
from classes.events.secretKeyEvents.secretKeyTagsEvents.secretKeyTagRemoved import *
from tests.commons.commonTargetEventTests_f import *

class Test_secretKeyTagRemoved_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the SecretKeyTagRemoved

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = SecretKeyTagRemoved
    target = SecretKeyTarget()
