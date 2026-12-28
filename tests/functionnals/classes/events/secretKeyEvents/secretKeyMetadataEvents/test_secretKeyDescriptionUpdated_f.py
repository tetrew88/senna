"""extra import"""
import unittest

"""core imports"""
from classes.events.secretKeyEvents.secretKeyMetadataEvents.secretKeyDescriptionUpdated import *
from tests.commons.commonTargetEventTests_f import *

class Test_secretKeyDescriptionUpdated_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the SecretKeyDescriptionUpdated

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = SecretKeyDescriptionUpdated
    target = SecretKeyTarget()
