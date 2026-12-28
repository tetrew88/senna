"""extra import"""
import unittest

"""core imports"""
from classes.events.secretKeyEvents.secretKeyMetadataEvents.secretKeyExtraDataUpdated import *
from tests.commons.commonTargetEventTests_f import *

class Test_secretKeyExtraDataUpdated_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the SecretKeyExtraDataUpdated

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = SecretKeyExtraDataUpdated
    target = SecretKeyTarget()
