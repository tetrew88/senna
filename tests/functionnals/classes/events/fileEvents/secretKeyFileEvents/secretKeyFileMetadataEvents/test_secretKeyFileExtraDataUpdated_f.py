"""extra import"""
import unittest

"""core imports"""
from classes.events.fileEvents.secretKeyFileEvents.secretKeyFileMetadataEvents.secretKeyFileExtraDataUpdated import *
from tests.commons.commonTargetEventTests_f import *

class Test_secretKeyFileExtraDataUpdated_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the SecretKeyFileExtraDataUpdated

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = SecretKeyFileExtraDataUpdated
    target = SecretKeyFileTarget()
