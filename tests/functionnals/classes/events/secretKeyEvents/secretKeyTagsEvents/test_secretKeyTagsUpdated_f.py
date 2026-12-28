"""extra import"""
import unittest

"""core imports"""
from classes.events.secretKeyEvents.secretKeyTagsEvents.secretKeyTagsUpdated import *
from tests.commons.commonTargetEventTests_f import *

class Test_secretKeyTagsUpdated_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the SecretKeyTagsUpdated

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = SecretKeyTagsUpdated
    target = SecretKeyTarget()
