"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.messageErrors.messageMetadataErrors.messageMetadataError import *
from tests.commons.commonTargetEventTests_s import *

class Test_messageMetadataError_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the MessageMetadataError

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = MessageMetadataError
    target = MessageTarget()
