"""extra import"""
import unittest

"""core imports"""
from classes.events.secretKeyEvents.secretKeyTagsEvents.secretKeyTagAdded import *
from tests.commons.commonTargetEventTests_f import *

class Test_secretKeyTagAdded_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the SecretKeyTagAdded

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = SecretKeyTagAdded
    target = SecretKeyTarget()
