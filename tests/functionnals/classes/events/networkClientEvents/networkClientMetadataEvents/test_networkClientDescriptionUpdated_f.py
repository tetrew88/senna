"""extra import"""
import unittest

"""core imports"""
from classes.events.networkClientEvents.networkClientMetadataEvents.networkClientDescriptionUpdated import *
from tests.commons.commonTargetEventTests_f import *

class Test_networkClientDescriptionUpdated_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the NetworkClientDescriptionUpdated

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = NetworkClientDescriptionUpdated
    target = NetworkClientTarget()
