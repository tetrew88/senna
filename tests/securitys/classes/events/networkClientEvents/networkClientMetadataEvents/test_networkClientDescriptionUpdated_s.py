"""extra import"""
import unittest

"""core imports"""
from classes.events.networkClientEvents.networkClientMetadataEvents.networkClientDescriptionUpdated import *
from tests.commons.commonTargetEventTests_s import *

class Test_networkClientDescriptionUpdated_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the NetworkClientDescriptionUpdated

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = NetworkClientDescriptionUpdated
    target = NetworkClientTarget()
