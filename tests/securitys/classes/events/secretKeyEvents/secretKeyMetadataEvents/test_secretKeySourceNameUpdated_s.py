"""extra import"""
import unittest

"""core imports"""
from classes.events.secretKeyEvents.secretKeyMetadataEvents.secretKeySourceNameUpdated import *
from tests.commons.commonTargetEventTests_s import *

class Test_secretKeySourceNameUpdated_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the SecretKeySourceNameUpdated

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = SecretKeySourceNameUpdated
    target = SecretKeyTarget()
